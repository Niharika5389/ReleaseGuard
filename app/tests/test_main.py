import time
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from main import app


class ShopApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.addCleanup(self.client.close)

    def test_health(self):
        response = self.client.get("/healthz")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "alive"})

    def test_readiness_during_warmup(self):
        with patch("main.started_at", time.monotonic()):
            response = self.client.get("/readyz")

        self.assertEqual(response.status_code, 503)

    def test_readiness_after_warmup(self):
        with patch("main.started_at", time.monotonic() - 4):
            response = self.client.get("/readyz")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ready"})

    def test_version(self):
        response = self.client.get("/version")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["version"], "1.0.0")

    def test_product_list(self):
        response = self.client.get("/api/products")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["version"], "1.0.0")
        self.assertEqual([item["id"] for item in response.json()["items"]], [1, 2])

    def test_product_lookup(self):
        response = self.client.get("/api/products/1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "Mug")

    def test_missing_product(self):
        response = self.client.get("/api/products/999")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"detail": "not found"})

    def test_create_orders(self):
        with patch("main.ORDERS", []):
            first = self.client.post("/api/orders")
            second = self.client.post("/api/orders")

        self.assertEqual(first.status_code, 201)
        self.assertEqual(first.json(), {"order_id": "o-1", "total": 19.0})
        self.assertEqual(second.status_code, 201)
        self.assertEqual(second.json()["order_id"], "o-2")

