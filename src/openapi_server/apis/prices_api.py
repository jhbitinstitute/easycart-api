# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.prices_api_base import BasePricesApi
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
from openapi_server.models.price import Price


router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/prices",
    responses={
        200: {"model": Price, "description": "Successful operation"},
        400: {"description": "Invalid input"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["prices"],
    summary="Add a new Price to the inventory.",
    response_model_by_alias=True,
)
async def add_price(
    price: Annotated[Price, Field(description="Create a new Price in the inventory")] = Body(None, description="Create a new Price in the inventory"),
) -> Price:
    """Add a new Price to the inventory."""
    if not BasePricesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BasePricesApi.subclasses[0]().add_price(price)


@router.get(
    "/prices",
    responses={
        200: {"model": List[Price], "description": "Successful operation"},
        400: {"description": "Invalid ID supplied"},
        404: {"description": "Price not found"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["prices"],
    summary="Retrieve a list of prices in the inventory.",
    response_model_by_alias=True,
)
async def get_prices(
) -> List[Price]:
    """Retrieve a list of prices in the inventory."""
    if not BasePricesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BasePricesApi.subclasses[0]().get_prices()
