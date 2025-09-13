# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.orders_api_base import BaseOrdersApi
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
from pydantic import Field
from typing import Any, List
from typing_extensions import Annotated
from openapi_server.models.error import Error
from openapi_server.models.order import Order


router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/orders",
    responses={
        200: {"model": Order, "description": "Successful operation"},
        400: {"description": "Invalid input"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["orders"],
    summary="Add a new Order to the inventory.",
    response_model_by_alias=True,
)
async def add_order(
    order: Annotated[Order, Field(description="Create a new Order in the inventory")] = Body(None, description="Create a new Order in the inventory"),
) -> Order:
    """Add a new Order to the inventory."""
    if not BaseOrdersApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseOrdersApi.subclasses[0]().add_order(order)


@router.get(
    "/orders",
    responses={
        200: {"model": List[Order], "description": "Successful operation"},
        400: {"description": "Invalid ID supplied"},
        404: {"description": "Order not found"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["orders"],
    summary="Retrieve a list of orders in the inventory.",
    response_model_by_alias=True,
)
async def get_orders(
) -> List[Order]:
    """Retrieve a list of orders in the inventory."""
    if not BaseOrdersApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseOrdersApi.subclasses[0]().get_orders()
