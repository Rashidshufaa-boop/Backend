from django.contrib import admin
from .models import (
    User,
    Hotel,
    Room,
    Guest,
    Supplier,
    Item,
    Receipt,
    ReceiptItem,
    TaxReturn,
    ReturnVerification,
    FraudCheck,
    ControlNumber,
    Payment,
    Penalty,
    AuditLog
)


models = [
    User,
    Hotel,
    Room,
    Guest,
    Supplier,
    Item,
    Receipt,
    ReceiptItem,
    TaxReturn,
    ReturnVerification,
    FraudCheck,
    ControlNumber,
    Payment,
    Penalty,
    AuditLog,
]

for model in models:
    admin.site.register(model)