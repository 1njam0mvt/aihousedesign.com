"""Shared Plan Studio snapshots with separate read and editor capabilities."""
import hashlib
import re
import secrets

import psycopg
from psycopg.types.json import Jsonb
from flask import Blueprint, current_app, jsonify, render_template, request

projects = Blueprint("projects", __name__)

SCHEMA = """
CREATE TABLE IF NOT EXISTS studio_projects (
    id text PRIMARY KEY,
    editor text NOT NULL,
    revision integer NOT NULL DEFAULT 1,
    drawing jsonb NOT NULL
);
CREATE TABLE IF NOT EXISTS studio_project_versions (
    project_id text NOT NULL REFERENCES studio_projects(id) ON DELETE CASCADE,
    revision integer NOT NULL,
    drawing jsonb NOT NULL,
    saved_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (project_id, revision)
);
"""
TYPES = {"wall", "door", "finish", "sofa", "table", "bed", "desk", "planting"}
TOKEN = re.compile(r"[a-zA-Z0-9_-]{24,64}")


def point(value):
    return (isinstance(value, list) and len(value) == 2 and
            all(type(n) in {int, float} and 0 <= n <= limit for n, limit in zip(value, (960, 640))))


def drawing_from(data):
    if not isinstance(data, dict) or data.get("version") != 1:
        return None
    width, shapes = data.get("width"), data.get("shapes")
    if type(width) not in {int, float} or not .1 <= width <= 1000 or not isinstance(shapes, list) or len(shapes) > 2000:
        return None
    clean = []
    for shape in shapes:
        if not isinstance(shape, dict):
            return None
        kind, color = shape.get("type"), shape.get("color")
        if (not isinstance(kind, str) or kind not in TYPES or not isinstance(color, str)
                or not re.fullmatch(r"#[0-9a-fA-F]{6}", color)
                or not point(shape.get("a")) or not point(shape.get("b"))):
            return None
        clean.append({key: shape[key] for key in ("type", "color", "a", "b")})
    return {"version": 1, "width": width, "shapes": clean}


def digest(token):
    return hashlib.sha256(token.encode()).hexdigest()


@projects.after_request
def private(response):
    response.cache_control.no_store = True
    response.headers["X-Robots-Tag"] = "noindex, nofollow"
    response.headers["Referrer-Policy"] = "no-referrer"
    return response


@projects.get("/projects/<project_id>")
def viewer(project_id):
    if not TOKEN.fullmatch(project_id):
        return jsonify(error="Invalid project link."), 404
    return render_template("shared_project.html", project_id=project_id)


@projects.route("/api/projects", defaults={"project_id": None}, methods=["POST"])
@projects.route("/api/projects/<project_id>", methods=["GET", "PUT"])
def project(project_id):
    if project_id and not TOKEN.fullmatch(project_id):
        return jsonify(error="Invalid project link."), 404
    if request.method != "GET":
        if request.content_length is None or not 0 < request.content_length <= 450_000:
            return jsonify(error="Drawing exceeds the project size limit."), 413
        body = request.get_json(silent=True)
        drawing = drawing_from(body.get("drawing")) if isinstance(body, dict) else None
        if drawing is None:
            return jsonify(error="Invalid drawing."), 400
    database = current_app.config.get("DATABASE_URL")
    if not database:
        return jsonify(error="Online project storage is unavailable. Save a project file to keep your work."), 503
    try:
        with psycopg.connect(database, connect_timeout=4) as db:
            if not db.execute("SELECT to_regclass('studio_project_versions')").fetchone()[0]:
                db.execute("SELECT pg_advisory_xact_lock(72498149)")
                db.execute(SCHEMA)
            if request.method == "POST":
                project_id, editor = secrets.token_urlsafe(24), secrets.token_urlsafe(32)
                db.execute("INSERT INTO studio_projects (id, editor, drawing) VALUES (%s, %s, %s)",
                           (project_id, digest(editor), Jsonb(drawing)))
                db.execute("INSERT INTO studio_project_versions (project_id, revision, drawing) VALUES (%s, 1, %s)",
                           (project_id, Jsonb(drawing)))
                return jsonify(id=project_id, editor=editor, revision=1), 201
            if request.method == "PUT":
                token = request.headers.get("Authorization", "").removeprefix("Bearer ")
                revision = body.get("revision")
                if not TOKEN.fullmatch(token) or type(revision) is not int or not 1 <= revision < 2_147_483_647:
                    return jsonify(error="Invalid editor credentials or revision."), 403
                row = db.execute("SELECT editor, revision, drawing FROM studio_projects WHERE id=%s FOR UPDATE",
                                 (project_id,)).fetchone()
                if not row or not secrets.compare_digest(row[0], digest(token)):
                    return jsonify(error="Editor access required."), 403
                if row[1] != revision:
                    return jsonify(error="A newer revision exists. Save your file and reload the shared project."), 409
                db.execute("""INSERT INTO studio_project_versions (project_id, revision, drawing)
                              VALUES (%s, %s, %s), (%s, %s, %s) ON CONFLICT DO NOTHING""",
                           (project_id, revision, Jsonb(row[2]), project_id, revision + 1, Jsonb(drawing)))
                db.execute("UPDATE studio_projects SET drawing=%s, revision=revision+1 WHERE id=%s",
                           (Jsonb(drawing), project_id))
                return jsonify(revision=revision + 1)
            row = db.execute("SELECT revision, drawing FROM studio_projects WHERE id=%s", (project_id,)).fetchone()
            if row is None:
                return jsonify(error="Project not found."), 404
            revisions = [item[0] for item in db.execute(
                "SELECT revision FROM studio_project_versions WHERE project_id=%s ORDER BY revision DESC LIMIT 30",
                (project_id,))]
            selected = request.args.get("revision", type=int)
            drawing = row[1]
            if selected and selected != row[0]:
                snapshot = db.execute("SELECT drawing FROM studio_project_versions WHERE project_id=%s AND revision=%s",
                                      (project_id, selected)).fetchone()
                if snapshot is None:
                    return jsonify(error="Revision not found."), 404
                drawing = snapshot[0]
            return jsonify(revision=row[0], selected=selected or row[0], revisions=revisions or [row[0]], drawing=drawing)
    except psycopg.Error:
        current_app.logger.warning("Shared project storage unavailable")
        return jsonify(error="Online project storage is unavailable. Save a project file to keep your work."), 503
