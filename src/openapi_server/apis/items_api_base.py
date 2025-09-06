# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import StrictInt
from typing import Any, List
from openapi_server.models.error import Error
from openapi_server.models.item import Item


class BaseItemsApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseItemsApi.subclasses = BaseItemsApi.subclasses + (cls,)
    async def add_item(
        self,
        item: Item,
    ) -> Item:
        """Add a new item to the inventory."""
        ...


    async def delete_item(
        self,
        id: StrictInt,
    ) -> Item:
        """Delete item with id."""
        ...


    async def find_item_by_id(
        self,
        id: StrictInt,
    ) -> Item:
        ...


    async def get_items(
        self,
    ) -> List[Item]:
        """Retrieve a list of items in the inventory."""
        ...


    async def update_item(
        self,
        id: StrictInt,
        item: Item,
    ) -> Item:
        """Add a new item to the inventory."""
        ...


    async def update_item_name(
        self,
        id: StrictInt,
        name: StrictInt,
    ) -> Item:
        """Add a new item to the inventory."""
        ...
