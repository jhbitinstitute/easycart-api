# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from pydantic import Field
from typing import Any, List
from typing_extensions import Annotated
from openapi_server.models.error import Error
from openapi_server.models.price import Price


class BasePricesApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BasePricesApi.subclasses = BasePricesApi.subclasses + (cls,)
    async def add_price(
        self,
        price: Annotated[Price, Field(description="Create a new Price in the inventory")],
    ) -> Price:
        """Add a new Price to the inventory."""
        ...


    async def get_prices(
        self,
    ) -> List[Price]:
        """Retrieve a list of prices in the inventory."""
        ...
