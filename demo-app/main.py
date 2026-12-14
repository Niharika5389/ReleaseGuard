from fastapi import FastAPI

VERSION = "v1"
PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 50000},
]

app = FastAPI(title="Demo Shop API", version=VERSION)


@app.get("/healthz")
def health():
    return {"status": "alive", "version": VERSION}


@app.get("/readyz")
def readiness():
    return {"status": "ready", "version": VERSION}


@app.get("/products")
def products():
    return {"version": VERSION, "products": PRODUCTS}