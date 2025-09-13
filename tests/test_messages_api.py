# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import Field  # noqa: F401
from typing import Any, List  # noqa: F401
from typing_extensions import Annotated  # noqa: F401
from openapi_server.models.error import Error  # noqa: F401
from openapi_server.models.message import Message  # noqa: F401


def test_add_message(client: TestClient):
    """Test case for add_message

    Add a new Message to the inventory.
    """
    message = {"order_id":"orderId","name":6,"id":0,"message":"message"}

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/messages",
    #    headers=headers,
    #    json=message,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_get_messages(client: TestClient):
    """Test case for get_messages

    Retrieve a list of messages in the inventory.
    """

    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/messages",
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

