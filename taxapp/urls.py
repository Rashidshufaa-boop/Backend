from django.urls import path
from .views import HotelSupplierReceiptAPIView
from .views import (
    LoginAPIView,

    UserAPIView,

    SupplierAPIView,
    HotelAPIView,

    RoomAPIView,
    GuestAPIView,

    ItemAPIView,
    ReceiptAPIView,
    ReceiptItemAPIView,

    TaxReturnAPIView,
    ReturnVerificationAPIView,

    FraudCheckAPIView,

    ControlNumberAPIView,
    PaymentAPIView,
    PenaltyAPIView,

    AuditLogAPIView,
)


urlpatterns = [

    # AUTH
    path(
        "login/",
        LoginAPIView.as_view()
    ),



    # USERS
    path(
        "users/",
        UserAPIView.as_view()
    ),

    path(
        "users/<int:pk>/",
        UserAPIView.as_view()
    ),



    # HOTEL
    path(
        "hotels/",
        HotelAPIView.as_view()
    ),

    path(
        "hotels/<int:pk>/",
        HotelAPIView.as_view()
    ),

    # HOTEL SUPPLIER RECEIPTS

    path(
        "hotel/receipts/",
        HotelSupplierReceiptAPIView.as_view()
    ),

    # SUPPLIER
    path(
        "suppliers/",
        SupplierAPIView.as_view()
    ),

    path(
        "suppliers/<int:pk>/",
        SupplierAPIView.as_view()
    ),



    # ROOM
    path(
        "rooms/",
        RoomAPIView.as_view()
    ),

    path(
        "rooms/<int:pk>/",
        RoomAPIView.as_view()
    ),



    # GUEST
    path(
        "guests/",
        GuestAPIView.as_view()
    ),

    path(
        "guests/<int:pk>/",
        GuestAPIView.as_view()
    ),



    # ITEMS
    path(
        "items/",
        ItemAPIView.as_view()
    ),

    path(
        "items/<int:pk>/",
        ItemAPIView.as_view()
    ),



    # RECEIPTS
    path(
        "receipts/",
        ReceiptAPIView.as_view()
    ),

    path(
        "receipts/<int:pk>/",
        ReceiptAPIView.as_view()
    ),



    # RECEIPT ITEMS
    path(
        "receipt-items/",
        ReceiptItemAPIView.as_view()
    ),

    path(
        "receipt-items/<int:pk>/",
        ReceiptItemAPIView.as_view()
    ),



    # TAX RETURNS
    path(
        "tax-returns/",
        TaxReturnAPIView.as_view()
    ),

    path(
        "tax-returns/<int:pk>/",
        TaxReturnAPIView.as_view()
    ),



    # VERIFICATION
    path(
        "verifications/",
        ReturnVerificationAPIView.as_view()
    ),



    # FRAUD
    path(
        "fraud-checks/",
        FraudCheckAPIView.as_view()
    ),



    # PAYMENT
    path(
        "control-numbers/",
        ControlNumberAPIView.as_view()
    ),


    path(
        "payments/",
        PaymentAPIView.as_view()
    ),
    
    path(
    "payments/<int:pk>/",
    PaymentAPIView.as_view()
),

    path(
        "penalties/",
        PenaltyAPIView.as_view()
    ),


    # AUDIT
    path(
        "audit-logs/",
        AuditLogAPIView.as_view()
    ),

]