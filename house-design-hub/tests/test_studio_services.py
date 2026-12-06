"""Check billing restrictions and cross-session votes without using a live Pollinations key."""
import os
import secrets
import unittest
from unittest.mock import Mock, patch

import psycopg
from app import app


class ImageBillingTest(unittest.TestCase):
    def test_generation_requires_quest_only_key(self):
        for info in ({"valid": True}, {"valid": True, "questPollenOnly": False}):
            with self.subTest(info=info), patch.dict(os.environ, POLLINATIONS_API_KEY="test"), \
                    patch("core.studio_images.requests.get", return_value=Mock(json=lambda: info)), \
                    patch("core.studio_images.requests.post") as generate:
                response = app.test_client().post("/api/studio/image",
                    headers={"X-Studio-Request": "image"}, data={"mode": "generate", "prompt": "A kitchen"})
                self.assertEqual(response.status_code, 503)
                generate.assert_not_called()


@unittest.skipUnless(os.getenv("TEST_DATABASE_URL"), "set TEST_DATABASE_URL to a local test database")
class VoteTest(unittest.TestCase):
    def test_same_account_has_one_vote_across_sessions(self):
        from psycopg import sql
        from psycopg.conninfo import make_conninfo
        url = os.environ["TEST_DATABASE_URL"]
        schema = "review_" + secrets.token_hex(8)
        with psycopg.connect(url, autocommit=True) as db:
            db.execute(sql.SQL("CREATE SCHEMA {}").format(sql.Identifier(schema)))
            self.addCleanup(self.drop_schema, url, schema)
        local_url = make_conninfo(url, options="-csearch_path=" + schema)
        with patch.dict(app.config, DATABASE_URL=local_url):
            from html.parser import HTMLParser
            class Inputs(HTMLParser):
                def handle_starttag(self, tag, attrs):
                    attrs = dict(attrs)
                    if tag == "input":
                        self.values[attrs.get("name") or attrs.get("aria-label")] = attrs.get("value")
            def fields(response):
                reader = Inputs()
                reader.values = {}
                reader.feed(response.text)
                return reader.values
            def submit(client, action, **data):
                form = fields(client.get("/design-challenges/"))
                return client.post("/design-challenges/", data={
                    "token": form["token"], "week": form.get("week", ""), "action": action, **data})
            first, other, returning = (app.test_client() for _ in range(3))
            code = fields(submit(first, "register"))["Private sign-in code"]
            submit(other, "register")
            for client, design in ((first, 1), (other, 2)):
                self.assertEqual(submit(client, "enter", design=design).status_code, 303)
            self.assertEqual(submit(first, "vote", design=1).status_code, 303)
            self.assertEqual(submit(returning, "login", code=code).status_code, 303)
            self.assertEqual(submit(returning, "vote", design=2).status_code, 303)
            with psycopg.connect(local_url) as db:
                self.assertEqual(db.execute("SELECT design FROM challenge_votes").fetchall(), [(2,)])

    @staticmethod
    def drop_schema(url, schema):
        from psycopg import sql
        with psycopg.connect(url) as db:
            db.execute(sql.SQL("DROP SCHEMA {} CASCADE").format(sql.Identifier(schema)))
