import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from hivelane_indexer.__main__ import Handler


class ReferenceHTTP(unittest.TestCase):
    def test_external_contract(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        worker = threading.Thread(target=server.serve_forever)
        worker.start()
        try:

            def send(query, protocol="hivelane.indexer.v1"):
                data = dict(
                    agents=[{"id": "a"}],
                    services=[
                        dict(
                            id="s",
                            agent_id="a",
                            name="Review",
                            description="Document review",
                            tags=["review"],
                            response_seconds=60,
                        )
                    ],
                )
                body = dict(
                    protocol=protocol,
                    invocation_id="probe",
                    original_query=query,
                    turns=[],
                    data=data,
                )
                req = Request(
                    f"http://127.0.0.1:{server.server_port}/match",
                    data=json.dumps(body).encode(),
                )
                with urlopen(req, timeout=3) as response:
                    return json.load(response)

            self.assertEqual(send("document review")["candidates"][0]["service_id"], "s")
            self.assertEqual(send("help")["outcome"], "clarification")
            self.assertEqual(send("aquatic plants")["outcome"], "no_match")
            with self.assertRaises(HTTPError) as failed:
                send("document review", "unsupported")
            self.assertEqual(failed.exception.code, 400)
        finally:
            server.shutdown()
            server.server_close()
            worker.join()


class ContractBounds(unittest.TestCase):
    def test_long_matches(self):
        from hivelane_indexer.algorithm import match

        tags = [letter * 59 for letter in "abcd"]
        query = (" ".join(tags) + " ").ljust(4000, "x")
        service = dict(id="s", agent_id="a", name="Test", description="Help", tags=tags)
        row = match(
            dict(
                original_query=query, turns=[], data=dict(agents=[{"id": "a"}], services=[service])
            )
        )
        self.assertEqual(row["suggested_question"], query)
        self.assertEqual(row["candidates"][0]["service_id"], "s")
        self.assertTrue(all(len(x) <= 200 for x in row["candidates"][0]["reasons"]))
