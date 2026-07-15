from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import (
    User,
    Hotel,
    Supplier,
    Room,
    Guest,
    Item,
    Receipt,
    TaxReturn,
    ReturnVerification,
    FraudCheck,
    ControlNumber,
    Payment,
    Penalty,
    AuditLog,
)


# =====================================================
# USER
# =====================================================

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
            'role',
            'phone',
            'created_at'
        ]


class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password",
            "role",
            "phone",
            "first_name",
            "last_name",
        ]

    def create(self, validated_data):

        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email"),
            password=validated_data["password"],
            role=validated_data["role"],
            phone=validated_data.get("phone"),
            first_name=validated_data.get("first_name", ""),
            last_name=validated_data.get("last_name", "")
        )

        return user



# ==========================
# ROOM SERIALIZER
# ==========================

class RoomSerializer(serializers.ModelSerializer):

    class Meta:
        model = Room
        fields = [
            "id",
            "room_number",
            "room_type",
            "price_per_night",
            "status",
        ]

    
        read_only_fields = [
            "id"
        ]



class GuestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Guest
        fields = "__all__"
        read_only_fields = ["hotel"]

    def create(self, validated_data):
        room = validated_data["room"]
        validated_data["hotel"] = room.hotel
        return super().create(validated_data)

    def update(self, instance, validated_data):
        room = validated_data.get("room", instance.room)
        validated_data["hotel"] = room.hotel
        return super().update(instance, validated_data)


# ==========================
# RECEIPT ITEM SERIALIZER
# ==========================
class ReceiptSerializer(serializers.ModelSerializer):

    hotel_name = serializers.CharField(
        source="hotel.hotel_name",
        read_only=True
    )


    supplier_name = serializers.CharField(
        source="supplier.supplier_name",
        read_only=True
    )


    class Meta:

        model = Receipt

        fields = [
            "id",
            "receipt_number",
            "receipt_date",
            "hotel",
            "hotel_name",
             "supplier",
            "supplier_name",
            "total_amount",
            "receipt_file",
            "status",
            "created_at"
        ]

# =====================================================
# ITEM
# =====================================================

class ItemSerializer(serializers.ModelSerializer):

    supplier_name = serializers.CharField(
        source="supplier.supplier_name",
        read_only=True
    )

    class Meta:
        model = Item
        fields = [
            "id",
            "item_code",
            "item_name",
            "category",
            "unit_price",
            "description",
            "supplier",
            "supplier_name",
            "created_at",
        ]

        read_only_fields = [
            "supplier",
            "created_at",
        ]
# =====================================================
# HOTEL
# =====================================================

class HotelSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Hotel
        fields = '__all__'


# =====================================================
# SUPPLIER
# =====================================================

class SupplierSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Supplier
        fields = '__all__'


# =====================================================
# TAX RETURN
# =====================================================

class TaxReturnSerializer(serializers.ModelSerializer):
    hotel_name = serializers.CharField(
        source="hotel.hotel_name",
        read_only=True
    )
    class Meta:

        model = TaxReturn

        fields = [
            "id",
            "hotel_name",
            "tax_period",
            "total_sales",
            "taxable_amount",
            "tax_rate",
            "declared_tax",
            "document",
            "status",
            "submitted_at",
        ]

        read_only_fields = [
            "id",
            "status",
            "submitted_at",
        ]

# =====================================================
# RECEIPT
# =====================================================

class ReceiptSerializer(serializers.ModelSerializer):

    class Meta:
        model = Receipt
        fields = [
            "id",
            "hotel",
            "receipt_number",
            "receipt_date",
            "receipt_file",
            "total_amount",
            "status",
            "created_at"
        ]

        read_only_fields = [
            "supplier",
            "status",
            "total_amount",
            "created_at"
        ]
# =====================================================
# RETURN VERIFICATION
# =====================================================

class ReturnVerificationSerializer(serializers.ModelSerializer):
    officer_name = serializers.CharField(
        source='officer.username',
        read_only=True
    )

    class Meta:
        model = ReturnVerification
        fields = '__all__'


# =====================================================
# FRAUD CHECK
# =====================================================

class FraudCheckSerializer(serializers.ModelSerializer):
    class Meta:
        model = FraudCheck
        fields = '__all__'


# =====================================================
# CONTROL NUMBER
# =====================================================

class ControlNumberSerializer(serializers.ModelSerializer):

    hotel_name = serializers.CharField(
        source="tax_return.hotel.hotel_name",
        read_only=True
    )


    class Meta:

        model = ControlNumber

        fields = [
            "id",
            "hotel_name",
            "control_no",
            "amount_due",
            "due_date",
            "generated_at",
        ]


# =====================================================
# PAYMENT
# =====================================================

class PaymentSerializer(serializers.ModelSerializer):

    hotel_name = serializers.CharField(
        source="control_number.tax_return.hotel.hotel_name",
        read_only=True
    )


    class Meta:

        model = Payment

        fields = [
            "id",
            "hotel_name",
            "amount_paid",
            "payment_reference",
            "payment_date",
            "status",
        ]

# =====================================================
# PENALTY
# =====================================================

class PenaltySerializer(serializers.ModelSerializer):

    hotel_name = serializers.CharField(
        source="control_number.tax_return.hotel.hotel_name",
        read_only=True
    )


    class Meta:

        model = Penalty

        fields = [
            "id",
            "hotel_name",
            "penalty_amount",
            "reason",
            "applied_at",
            "status",
        ]


# =====================================================
# AUDIT LOG
# =====================================================

class AuditLogSerializer(serializers.ModelSerializer):

    username = serializers.CharField(
        source="user.username",
        read_only=True
    )


    class Meta:

        model = AuditLog

        fields = [
            "id",
            "username",
            "action",
            "entity_name",
            "entity_id",
            "action_time",
        ]

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    role = serializers.CharField()

    def validate(self, attrs):
        username = attrs.get("username")
        password = attrs.get("password")
        role = attrs.get("role")

        user = authenticate(username=username, password=password)

        if not user:
            raise serializers.ValidationError("Invalid username or password.")

        if user.role != role:
            raise serializers.ValidationError(
                f"You are not registered as {role}."
            )

        refresh = RefreshToken.for_user(user)

        return {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user": {
                "id": user.id,
                "username": user.username,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "email": user.email,
                "role": user.role,
            },
        }