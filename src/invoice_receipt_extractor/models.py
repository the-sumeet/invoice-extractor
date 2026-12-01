from pydantic import BaseModel, Field, model_validator

class LineItem(BaseModel):
    description: str
    quantity: int | None = None
    price: float

class InvoiceData(BaseModel):
    reasoning: str
    vendor_name: str
    line_items: list[LineItem] = Field(default_factory=list)
    tax: float = 0.0
    discount: float = 0.0
    total_amount: float

    @model_validator(mode="after")
    def check_totals(self) -> "InvoiceData":
        if self.line_items:
            items_sum = sum(item.price * (item.quantity or 1) for item in self.line_items)
            expected_total = items_sum + self.tax - self.discount
            if abs(expected_total - self.total_amount) > 0.01:
                raise ValueError(
                    f"Items ({items_sum}) + tax ({self.tax}) - discount ({self.discount}) "
                    f"= {expected_total}, which does not match total ({self.total_amount})."
                )
        return self