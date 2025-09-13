# coding: utf-8

import os
from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.items_api_base import BaseItemsApi
import openapi_server.impl
from sqlalchemy.orm import Session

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
from pydantic import Field, StrictInt, StrictStr
from typing import Any, List, Optional
from typing_extensions import Annotated
from openapi_server.models.error import Error
from openapi_server.models.item import Item
from openapi_server.config.db import get_db
from openapi_server.entity.schema import ItemRead
from openapi_server.entity.item_entity import Item as ItemModel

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
    item: Annotated[Item, Field(description="Create a new item in the inventory")] = Body(None, description="Create a new item in the inventory"),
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
    id: Annotated[StrictInt, Field(description="ID of item to delete")] = Path(..., description="ID of item to delete"),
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
    id: Annotated[StrictInt, Field(description="ID of item to return")] = Path(..., description="ID of item to return"),
) -> Item:
    if not BaseItemsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseItemsApi.subclasses[0]().find_item_by_id(id)


@router.get(
    "/items",
    responses={
        200: {"description": "Successful operation"},
        400: {"description": "Invalid query supplied"},
        404: {"description": "No items found"},
        422: {"description": "Validation exception"},
        "default": {"description": "Unexpected error"},
    },
    tags=["items"],
    summary="Retrieve a list of items in the inventory.",
    response_model=List[Item],
    response_model_by_alias=True,
)
def get_items(
    name: Optional[str] = Query(None, alias="name", description="Filter by item name (case-insensitive)"),
    db: Session = Depends(get_db),
) -> List[Item]:
    """Retrieve a list of items in the inventory, optionally filtered by name."""
    q = db.query(ItemModel)
    if name:
        q = q.filter(ItemModel.name.ilike(f"%{name}%"))
    items = q.order_by(ItemModel.id.asc()).all()
    return items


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
    id: Annotated[StrictInt, Field(description="ID of item to return")] = Path(..., description="ID of item to return"),
    item: Annotated[Item, Field(description="Create a new item in the inventory")] = Body(None, description="Create a new item in the inventory"),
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
    id: Annotated[StrictInt, Field(description="ID of item to return")] = Path(..., description="ID of item to return"),
    name: Annotated[StrictInt, Field(description="new value of name for item with id")] = Path(..., description="new value of name for item with id"),
) -> Item:
    """Add a new item to the inventory."""
    if not BaseItemsApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseItemsApi.subclasses[0]().update_item_name(id, name)
