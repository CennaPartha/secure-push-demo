"""A tiny customer API used to try out the checks. All data is made up."""

import logging
import os
import secrets

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
bearer = HTTPBearer(auto_error=False)
log = logging.getLogger(__name__)

CUSTOMERS = {
    1: {"id": 1, "company": "north", "name": "Test Customer One", "email": "one@example.com"},
    2: {"id": 2, "company": "south", "name": "Test Customer Two", "email": "two@example.com"},
}


def current_company(login: HTTPAuthorizationCredentials | None = Depends(bearer)) -> str:
    """Return the company of the caller, or refuse the request."""
    for company, variable in (("north", "NORTH_TOKEN"), ("south", "SOUTH_TOKEN")):
        expected = os.environ.get(variable)
        if login and expected and secrets.compare_digest(login.credentials.encode(), expected.encode()):
            return company
    raise HTTPException(status_code=401, detail="Login required")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/customers")
def list_customers(company: str = Depends(current_company)) -> list[dict]:
    return [c for c in CUSTOMERS.values() if c["company"] == company]


@app.get("/customers/{customer_id}")
def get_customer(customer_id: int, company: str = Depends(current_company)) -> dict:
    customer = CUSTOMERS.get(customer_id)
    if customer is None or customer["company"] != company:
        raise HTTPException(status_code=404, detail="Not found")
    log.info("customer opened: %s", customer)
    return customer
