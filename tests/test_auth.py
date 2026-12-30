"""Every route must refuse a caller who has not logged in."""

import re

from fastapi.routing import APIRoute
from fastapi.testclient import TestClient

from app.main import app

# Adding a route here makes it public. A code owner must approve that.
PUBLIC = {"/health"}


def test_every_route_requires_a_login():
    client = TestClient(app)
    open_routes = []
    for route in app.routes:
        # Fail on anything this test does not know how to check (routers, mounts).
        assert isinstance(route, APIRoute), f"this test cannot check {route!r}: extend it"
        if route.path in PUBLIC:
            continue
        path = re.sub(r"\{[^}]+\}", "1", route.path)
        for method in route.methods:
            status = client.request(method, path).status_code
            if status not in (401, 403):
                open_routes.append(f"{method} {route.path} answered {status} without a login")
    assert not open_routes, "\n".join(open_routes)
