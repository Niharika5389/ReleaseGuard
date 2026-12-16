import socket
import time

from fastapi import FastAPI, HTTPException
PRODUCTS = [
    {"id": 1, "name": "Mug", "price": 9.50},
    {"id": 2, "name": "Notebook", "price": 4.00},
]
ORDERS = []
VERSION = "1.0.0"
started_at = time.monotonic()

app = FastAPI(title="Demo Shop API", version=VERSION)


@app.get("/healthz")
def health():
    return {"status": "alive"}


@app.get("/readyz")
def readiness():
    if time.monotonic() - started_at < 3:
        raise HTTPException(status_code=503, detail="warming up")
    return {"status": "ready"}


@app.get("/version")
def version():
    return {
        "version": VERSION,
        "fault_profile": "none",
        "pod": socket.gethostname(),
    }

@app.get("/api/products")
def list_products():
    return {"items": PRODUCTS, "version": VERSION}


@app.get("/api/products/{id}")
def get_product(id: int):
    for product in PRODUCTS:
        if product["id"] == id:
            return product

    raise HTTPException(status_code=404, detail="not found")

@app.post("/api/orders", status_code=201)
async def create_order():
    order = {
        "order_id": f"o-{len(ORDERS) + 1}",
        "total": 19.0,
    }
    ORDERS.append(order)
    return order
