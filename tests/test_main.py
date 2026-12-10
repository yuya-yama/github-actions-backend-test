import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from main import app


class HelloApiTests(unittest.TestCase):
    def test_hello_returns_message_and_prints(self):
        with TestClient(app) as client, patch("builtins.print") as mock_print:
            response = client.get("/hello")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"message": "Hello, GitHub Actions!"},
        )
        mock_print.assert_called_once_with(
            "Hello API was called",
            flush=True,
        )


if __name__ == "__main__":
    unittest.main()
