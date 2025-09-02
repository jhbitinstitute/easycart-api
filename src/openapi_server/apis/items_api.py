# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.items_api_base import BaseItemsApi
import openapi_server.impl

from fastapi import (  # noqa: F401
    APIRouter,
    Body,
    Cookie,
    Depends,
    Form,
    Header,
    HTTPException,
    Path,
    Query,
    Response,
    Security,
    status,
)

from openapi_server.models.extra_models import TokenModel  # noqa: F401
from pydantic import StrictInt
from typing import Any, List
from openapi_server.models.error import Error
from openapi_server.models.item import Item


router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/items",
    responses={
        200: {"model": Item, "description": "Successful operation"},
        400: {"description": "Invalid input"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["items"],
    summary="Add a new item to the inventory.",
    response_model_by_alias=True,
)
async def add_item(
    item: Item = Body(None, description=""),
) -> Item:
    """Add a new item to the inventory."""
    if not BaseItemsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseItemsApi.subclasses[0]().add_item(item)


@router.delete(
    "/items/{id}",
    responses={
        200: {"model": Item, "description": "Successful operation"},
        400: {"description": "Invalid input"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["items"],
    summary="Delete item with id",
    response_model_by_alias=True,
)
async def delete_item(
    id: StrictInt = Path(..., description=""),
) -> Item:
    """Delete item with id."""
    if not BaseItemsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseItemsApi.subclasses[0]().delete_item(id)


@router.get(
    "/items/{id}",
    responses={
        200: {"model": Item, "description": "successful operation"},
        400: {"description": "Invalid status value"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["items"],
    summary="Finds Item by id.",
    response_model_by_alias=True,
)
async def find_item_by_id(
    id: StrictInt = Path(..., description=""),
) -> Item:
    if not BaseItemsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseItemsApi.subclasses[0]().find_item_by_id(id)


@router.get(
    "/items",
    responses={
        200: {"model": List[Item], "description": "Successful operation"},
        400: {"description": "Invalid ID supplied"},
        404: {"description": "Item not found"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["items"],
    summary="Retrieve a list of items in the inventory.",
    response_model_by_alias=True,
)
async def get_items(
) -> List[Item]:
    """Retrieve a list of items in the inventory."""
    if not BaseItemsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseItemsApi.subclasses[0]().get_items()


@router.put(
    "/items/{id}",
    responses={
        200: {"model": Item, "description": "Successful operation"},
        400: {"description": "Invalid input"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["items"],
    summary="Add a new item to the inventory.",
    response_model_by_alias=True,
)
async def update_item(
    id: StrictInt = Path(..., description=""),
    item: Item = Body(None, description=""),
) -> Item:
    """Add a new item to the inventory."""
    if not BaseItemsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseItemsApi.subclasses[0]().update_item(id, item)


@router.patch(
    "/items/{id}/name/{name}",
    responses={
        200: {"model": Item, "description": "Successful operation"},
        400: {"description": "Invalid input"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["items"],
    summary="Add a new item to the inventory.",
    response_model_by_alias=True,
)
async def update_item_name(
    id: StrictInt = Path(..., description=""),
    name: StrictInt = Path(..., description=""),
) -> Item:
    """Add a new item to the inventory."""
    if not BaseItemsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseItemsApi.subclasses[0]().update_item_name(id, name)
