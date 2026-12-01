from pydantic import BaseModel, Field, model_validator

class LineItem(BaseModel):
    description: str
    quantity: int | None = None
    price: float

class InvoiceData(BaseModel):
    reasoning: str = Field(description="Step-by-step notes identifying vendor, date, items, tax, and totals.")
    vendor_name: str
    invoice_date: str | None = None
    line_items: list[LineItem] = Field(default_factory=list)
    total_amount: float
