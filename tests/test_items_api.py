# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import Field, StrictInt, StrictStr  # noqa: F401
from typing import Any, List, Optional  # noqa: F401
from typing_extensions import Annotated  # noqa: F401
from openapi_server.models.error import Error  # noqa: F401
from openapi_server.models.item import Item  # noqa: F401


def test_add_item(client: TestClient):
    """Test case for add_item

    Add a new item to the inventory.
    """
    item = {"flavor":"flavor","item_type":"Box","name":"name","description":"description","id":0}

    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/items",
    #    headers=headers,
    #    json=item,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_delete_item(client: TestClient):
    """Test case for delete_item

    Delete item with id
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "DELETE",
    #    "/items/{id}".format(id=56),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_find_item_by_id(client: TestClient):
    """Test case for find_item_by_id

    Finds Item by id.
    """

    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/items/{id}".format(id=56),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_get_items(client: TestClient):
    """Test case for get_items

    Retrieve a list of items in the inventory.
    """
    params = [("name", 'name_example')]
    headers = {
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/items",
    #    headers=headers,
    #    params=params,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_update_item(client: TestClient):
    """Test case for update_item

    Add a new item to the inventory.
    """
    item = {"flavor":"flavor","item_type":"Box","name":"name","description":"description","id":0}

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "PUT",
    #    "/items/{id}".format(id=56),
    #    headers=headers,
    #    json=item,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_update_item_name(client: TestClient):
    """Test case for update_item_name

    Add a new item to the inventory.
    """

    headers = {
    }
    # uncomment below to make a request
    #response = client.request(
    #    "PATCH",
    #    "/items/{id}/name/{name}".format(id=56, name=56),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

