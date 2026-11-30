from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


# ---------- PRODUCT SCHEMAS ----------

class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )

    price: float = Field(gt=0)

    stock: int = Field(ge=0)


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )

    price: Optional[float] = Field(
        default=None,
        gt=0
    )

    stock: Optional[int] = Field(
        default=None,
        ge=0
    )


class ProductResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    stock: int

    model_config = ConfigDict(from_attributes=True)


# ---------- ORDER SCHEMAS ----------

class OrderCreate(BaseModel):
    product_id: int = Field(gt=0)

    quantity: int = Field(gt=0)


class OrderResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    total_price: float
    status: str

    model_config = ConfigDict(from_attributes=True)