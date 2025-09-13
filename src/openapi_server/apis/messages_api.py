# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.messages_api_base import BaseMessagesApi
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
from openapi_server.models.message import Message


router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/messages",
    responses={
        200: {"model": Message, "description": "Successful operation"},
        400: {"description": "Invalid input"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["messages"],
    summary="Add a new Message to the inventory.",
    response_model_by_alias=True,
)
async def add_message(
    message: Annotated[Message, Field(description="Create a new Message in the inventory")] = Body(None, description="Create a new Message in the inventory"),
) -> Message:
    """Add a new Message to the inventory."""
    if not BaseMessagesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseMessagesApi.subclasses[0]().add_message(message)


@router.get(
    "/messages",
    responses={
        200: {"model": List[Message], "description": "Successful operation"},
        400: {"description": "Invalid ID supplied"},
        404: {"description": "Message not found"},
        422: {"description": "Validation exception"},
        "default": {"model": Error, "description": "Unexpected error"},
    },
    tags=["messages"],
    summary="Retrieve a list of messages in the inventory.",
    response_model_by_alias=True,
)
async def get_messages(
) -> List[Message]:
    """Retrieve a list of messages in the inventory."""
    if not BaseMessagesApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseMessagesApi.subclasses[0]().get_messages()
