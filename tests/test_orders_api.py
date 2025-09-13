# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import Field  # noqa: F401
from typing import Any, List  # noqa: F401
from typing_extensions import Annotated  # noqa: F401
from openapi_server.models.error import Error  # noqa: F401
from openapi_server.models.order import Order  # noqa: F401


def test_add_order(client: TestClient):
    """Test case for add_order

    Add a new Order to the inventory.
    """
    order = {"item_id":198772,"quantity":7,"updated_by":"updatedBy","created_by":"createdBy","created":"2000-01-23T04:56:07.000+00:00","id":10,"complete":1,"updated":"2000-01-23T04:56:07.000+00:00","status":"approved"}

    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/orders",
    #    headers=headers,
    #    json=order,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_get_orders(client: TestClient):
    """Test case for get_orders

    Retrieve a list of orders in the inventory.
    """

    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/orders",
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

