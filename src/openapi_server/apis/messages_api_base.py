# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import Field
from typing import Any, List
from typing_extensions import Annotated
from openapi_server.models.error import Error
from openapi_server.models.message import Message


class BaseMessagesApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseMessagesApi.subclasses = BaseMessagesApi.subclasses + (cls,)
    async def add_message(
        self,
        message: Annotated[Message, Field(description="Create a new Message in the inventory")],
    ) -> Message:
        """Add a new Message to the inventory."""
        ...


    async def get_messages(
        self,
    ) -> List[Message]:
        """Retrieve a list of messages in the inventory."""
        ...
