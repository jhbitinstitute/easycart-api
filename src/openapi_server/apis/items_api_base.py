# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import Field, StrictInt, StrictStr
from typing import Any, List, Optional
from typing_extensions import Annotated
from openapi_server.models.error import Error
from openapi_server.models.item import Item


class BaseItemsApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseItemsApi.subclasses = BaseItemsApi.subclasses + (cls,)
    async def add_item(
        self,
        item: Annotated[Item, Field(description="Create a new item in the inventory")],
    ) -> Item:
        """Add a new item to the inventory."""
        ...


    async def delete_item(
        self,
        id: Annotated[StrictInt, Field(description="ID of item to delete")],
    ) -> Item:
        """Delete item with id."""
        ...


    async def find_item_by_id(
        self,
        id: Annotated[StrictInt, Field(description="ID of item to return")],
    ) -> Item:
        ...


    async def get_items(
        self,
        name: Annotated[Optional[StrictStr], Field(description="name of item to return")],
    ) -> List[Item]:
        """Retrieve a list of items in the inventory."""
        ...


    async def update_item(
        self,
        id: Annotated[StrictInt, Field(description="ID of item to return")],
        item: Annotated[Item, Field(description="Create a new item in the inventory")],
    ) -> Item:
        """Add a new item to the inventory."""
        ...


    async def update_item_name(
        self,
        id: Annotated[StrictInt, Field(description="ID of item to return")],
        name: Annotated[StrictInt, Field(description="new value of name for item with id")],
    ) -> Item:
        """Add a new item to the inventory."""
        ...
