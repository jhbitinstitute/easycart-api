# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import Field
from typing import Any, List
from typing_extensions import Annotated
from openapi_server.models.error import Error
from openapi_server.models.order import Order


class BaseOrdersApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseOrdersApi.subclasses = BaseOrdersApi.subclasses + (cls,)
    async def add_order(
        self,
        order: Annotated[Order, Field(description="Create a new Order in the inventory")],
    ) -> Order:
        """Add a new Order to the inventory."""
        ...


    async def get_orders(
        self,
    ) -> List[Order]:
        """Retrieve a list of orders in the inventory."""
        ...
