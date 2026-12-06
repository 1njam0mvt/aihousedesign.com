"""Weekly catalog challenges backed by Postgres and reusable private participant codes."""
import hashlib
import secrets
from datetime import datetime, timedelta, timezone

import psycopg
from flask import Blueprint, abort, current_app, redirect, render_template, request, session, url_for

from . import catalog

community = Blueprint("community", __name__)

SCHEMA = """
CREATE TABLE IF NOT EXISTS challenge_users (id text PRIMARY KEY);
CREATE TABLE IF NOT EXISTS challenge_entries (
    week date NOT NULL, design integer NOT NULL, owner text NOT NULL REFERENCES challenge_users,
    PRIMARY KEY (week, design), UNIQUE (week, owner));
CREATE TABLE IF NOT EXISTS challenge_votes (
    week date NOT NULL, design integer NOT NULL, voter text NOT NULL REFERENCES challenge_users,
    PRIMARY KEY (week, voter), FOREIGN KEY (week, design) REFERENCES challenge_entries (week, design));
"""


def initialize(db):
    # Serialize first-run table creation across gunicorn workers.
    if not db.execute("SELECT to_regclass('challenge_votes')").fetchone()[0]:
        db.execute("SELECT pg_advisory_xact_lock(72498146)")
        db.execute(SCHEMA)


def form_action(db, week, viewer):
    action = request.form.get("action")
    if action == "logout":
        session.clear()
    elif action in ("register", "login"):
        code = secrets.token_urlsafe(32) if action == "register" else request.form.get("code", "").strip()
        identity = hashlib.sha256(code.encode()).hexdigest()
        if action == "register":
            db.execute("INSERT INTO challenge_users VALUES (%s)", (identity,))
        elif not db.execute("SELECT 1 FROM challenge_users WHERE id=%s", (identity,)).fetchone():
            return redirect(url_for(".challenges", notice="invalid"), code=303)
        session.clear()
        session["participant"] = identity
        if action == "register":
            return render_template("participant_code.html", code=code)
    else:
        if not viewer:
            abort(403)
        if request.form.get("week") != week:
            abort(409)
        design = request.form.get("design", type=int)
        if design not in catalog.BY_ID:
            abort(400)
        if action == "enter":
            row = db.execute("""INSERT INTO challenge_entries VALUES (%s,%s,%s)
                                ON CONFLICT DO NOTHING RETURNING design""", (week, design, viewer)).fetchone()
            if row is None:
                return redirect(url_for(".challenges", notice="duplicate"), code=303)
        elif action == "vote":
            if not db.execute("SELECT 1 FROM challenge_entries WHERE week=%s AND design=%s", (week, design)).fetchone():
                abort(400)
            db.execute("""INSERT INTO challenge_votes VALUES (%s,%s,%s)
                          ON CONFLICT(week,voter) DO UPDATE SET design=excluded.design""", (week, design, viewer))
        else:
            abort(400)
    return redirect(url_for(".challenges"), code=303)


@community.after_request
def private_response(response):
    response.cache_control.no_store = True
    return response


@community.route("/design-challenges/", methods=["GET", "POST"])
def challenges():
    today = datetime.now(timezone.utc).date()
    week = (today - timedelta(days=today.weekday())).isoformat()
    token = session.setdefault("challenge_token", secrets.token_urlsafe(24))
    viewer = session.get("participant")
    selected = request.args.get("round", week)
    url = current_app.config.get("DATABASE_URL")
    try:
        if not url:
            raise psycopg.OperationalError()
        with psycopg.connect(url, connect_timeout=4) as db:
            initialize(db)
            if request.method == "POST":
                if not secrets.compare_digest(token.encode(), request.form.get("token", "").encode()):
                    abort(403)
                return form_action(db, week, viewer)
            rounds = [r[0].isoformat() for r in db.execute(
                "SELECT DISTINCT week FROM challenge_entries WHERE week < %s ORDER BY week DESC", (week,))]
            if selected != week and selected not in rounds:
                abort(404)
            entries = [(catalog.meta(catalog.BY_ID[design]), count, chosen)
                       for design, count, chosen in db.execute("""
                           SELECT e.design,count(v.voter),bool_or(v.voter=%s) FROM challenge_entries e
                           LEFT JOIN challenge_votes v USING (week,design) WHERE e.week=%s
                           GROUP BY e.design ORDER BY count(v.voter) DESC,e.design""", (viewer, selected))]
    except psycopg.OperationalError:
        return render_template("challenges.html", unavailable=True), 503
    return render_template("challenges.html", week=week, selected=selected, entries=entries,
                           rounds=rounds, token=token, viewer=viewer, notice=request.args.get("notice"))
