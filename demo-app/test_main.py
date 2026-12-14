import unittest

from fastapi.testclient import TestClient
from main import app


class ShopApiTests(unittest.TestCase):
    def test_health_reports_alive(self):
        with TestClient(app) as client:
            response = client.get("/healthz")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "alive", "version": "v1"})

    def test_readiness_reports_ready(self):
        with TestClient(app) as client:
            response = client.get("/readyz")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ready", "version": "v1"})

    def test_products_returns_static_catalog(self):
        with TestClient(app) as client:
            response = client.get("/products")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {
                "version": "v1",
                "products": [{"id": 1, "name": "Laptop", "price": 50000}],
            },
        )