"""Send the examples of docs/surfaces/rest-api.md to a real local Taskinity server.

The page is the test data: each ```http block is a request, and the ```json block after it
is the expected status (title) and a part of the expected answer.
"""

import http.client
import json
import re
import tempfile
import threading
import time
import unittest
from pathlib import Path

from taskinity.access import AccessPolicy
from taskinity.rest_api import TaskinityRestServer

PAGE = Path(__file__).resolve().parents[1] / "docs" / "surfaces" / "rest-api.md"
EXAMPLE = re.compile(r'```http\n(.*?)```\s+```json title="(\d{3})"\n(.*?)```', re.S)


def examples(name):
    text = PAGE.read_text(encoding="utf-8")
    section = text.split(f"<!-- examples:{name} -->")[1].split("<!-- examples:end -->")[0]
    found = [(request, int(status), json.loads(answer)) for request, status, answer in EXAMPLE.findall(section)]
    if not found or len(found) != section.count("```http"):
        raise AssertionError(f"every request in '{name}' needs an answer")
    return found


def grants():
    return re.search(r'```json title="grants.json"\n(.*?)```', PAGE.read_text(encoding="utf-8"), re.S).group(1)


def difference(expected, actual, where="answer"):
    """First place where the documented part is not in the answer."""
    if isinstance(expected, dict) and isinstance(actual, dict):
        for key, value in expected.items():
            if key not in actual:
                return f"{where}.{key} is missing"
            found = difference(value, actual[key], f"{where}.{key}")
            if found:
                return found
        return None
    same = type(expected) is type(actual) and expected == actual
    return None if same else f"{where}: documented {expected!r}, got {actual!r}"


def send(port, request):
    head, _, body = request.partition("\n\n")
    first, *headers = head.strip().splitlines()
    method, path = first.split()
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    try:
        connection.request(method, path, body.strip() or None, dict(line.split(": ", 1) for line in headers))
        response = connection.getresponse()
        return response.status, json.loads(response.read())
    finally:
        connection.close()


def verify(token):
    claims = {"iss": "https://personauth.com", "sub": "pa_example", "aud": "lockerless-cli", "exp": time.time() + 600}
    return claims | {"reader": {}, "expired": {"exp": time.time() - 1}, "other-app": {"aud": "another-app"}}[token]


class RestExamplesTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def serve(self, **options):
        server = TaskinityRestServer(self.root / "ws", port=0, **options)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        return server.server_port

    def replay(self, name, port):
        for request, status, expected in examples(name):
            with self.subTest(request=request.strip()):
                actual_status, actual = send(port, request)
                self.assertEqual(status, actual_status, actual)
                self.assertIsNone(difference(expected, actual))

    def test_local_examples(self):
        self.replay("local", self.serve())

    def test_permission_examples(self):
        port = self.serve()
        for path, body in (("workspaces/init", {"target": "github.com/acme/app"}),
                           ("projects/github.com/acme/app/tickets", {"title": "Check the invoice"})):
            status, answer = send(port, f"POST /api/v1/{path}\n\n{json.dumps(body)}")
            self.assertEqual(201, status, answer)
        grants_file = self.root / "grants.json"
        grants_file.write_text(grants(), encoding="utf-8")
        self.replay("auth", self.serve(require_auth=True, token_verifier=verify, access_policy=AccessPolicy(grants_file)))

    def test_page_describes_the_tested_version(self):
        pinned = (Path(__file__).parent / "requirements.txt").read_text(encoding="utf-8").strip().rsplit("@", 1)[1]
        described = set(re.findall(r"taskinity/python(?:@|/tree/)([0-9a-f]{40})", PAGE.read_text(encoding="utf-8")))
        self.assertEqual({pinned}, described)

    def test_difference_finds_a_wrong_answer(self):
        self.assertIsNotNone(difference({"a": {"b": 1}}, {"a": {"b": 2}}))
        self.assertIsNotNone(difference({"a": 1}, {}))
        self.assertIsNone(difference({"a": 1}, {"a": 1, "extra": 2}))


if __name__ == "__main__":
    unittest.main()
