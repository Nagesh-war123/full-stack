from pydantic import BaseModel, Field, field_validator


class ProductBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = None
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    in_stock: bool = True

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Product name cannot be empty")
        return value


class ProductCreate(ProductBase):
    """
    Request model for creating a product.
    Client must send these fields in JSON body.
    """
    pass


class ProductUpdate(BaseModel):
    """
    Request model for updating a product.
    All fields are optional because user may update only one field.
    """
    name: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = None
    price: float | None = Field(default=None, gt=0)
    quantity: int | None = Field(default=None, ge=0)
    in_stock: bool | None = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str | None) -> str | None:
        if value is not None and not value.strip():
            raise ValueError("Product name cannot be empty")
        return value


class ProductResponse(ProductBase):
    """
    Response model.
    This controls what API returns to client.
    """
    id: int

    model_config = {
        "from_attributes": True
    }
