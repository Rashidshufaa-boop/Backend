from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from .serializers import LoginSerializer
from .models import *
from .serializers import *
from rest_framework.permissions import AllowAny, IsAuthenticated

from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated

class UserAPIView(APIView):

    def get_permissions(self):
        """
        Allow anyone to register.
        Require authentication for all other actions.
        """
        if self.request.method == "POST":
            return [AllowAny()]
        return [IsAuthenticated()]

    # =====================================
    # GET USER(S)
    # =====================================
    def get(self, request, pk=None):

        if pk:
            try:
                user = User.objects.get(pk=pk)
                return Response(UserSerializer(user).data)

            except User.DoesNotExist:
                return Response(
                    {"error": "User not found"},
                    status=status.HTTP_404_NOT_FOUND
                )

        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

    # =====================================
    # CREATE USER
    # =====================================
    def post(self, request):

        serializer = UserCreateSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()   # Uses create_user()

            return Response(
                UserSerializer(user).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # =====================================
    # UPDATE USER
    # =====================================
    def put(self, request, pk):

        try:
            user = User.objects.get(pk=pk)

        except User.DoesNotExist:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        password = request.data.pop("password", None)

        serializer = UserSerializer(
            user,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            if password:
                user.set_password(password)
                user.save()

            return Response(UserSerializer(user).data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # =====================================
    # DELETE USER
    # =====================================
    def delete(self, request, pk):

        try:
            user = User.objects.get(pk=pk)

        except User.DoesNotExist:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        user.delete()

        return Response(
            {"message": "User deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )
    
# =====================================================
# RECEIPT CRUD
# =====================================================

class ReceiptAPIView(APIView):

    permission_classes = [IsAuthenticated]


    # ============================
    # GET ALL / SINGLE
    # ============================

    def get(self, request, pk=None):

        if pk:

            try:
                receipt = Receipt.objects.get(pk=pk)

            except Receipt.DoesNotExist:
                return Response(
                    {
                        "error": "Receipt not found"
                    },
                    status=status.HTTP_404_NOT_FOUND
                )


            return Response(
                ReceiptSerializer(receipt).data
            )


        # Supplier sees only his receipts
        if hasattr(request.user, "supplier"):

            receipts = Receipt.objects.filter(
                supplier=request.user.supplier
            )

        else:

            receipts = Receipt.objects.all()


        return Response(
            ReceiptSerializer(
                receipts,
                many=True
            ).data
        )


    # ============================
    # CREATE RECEIPT
    # ============================

    def post(self, request):

        try:

            supplier = Supplier.objects.get(
                user=request.user
            )


        except Supplier.DoesNotExist:

            return Response(
                {
                    "error":
                    "Supplier profile not found for this user"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        serializer = ReceiptSerializer(
            data=request.data
        )


        if serializer.is_valid():


            receipt = serializer.save(
                supplier=supplier
            )


            return Response(
                {
                    "message":
                    "Receipt uploaded successfully",

                    "receipt":
                    ReceiptSerializer(receipt).data
                },
                status=status.HTTP_201_CREATED
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    # ============================
    # UPDATE RECEIPT
    # ============================

    def put(self, request, pk):

        try:

            receipt = Receipt.objects.get(
                pk=pk
            )

        except Receipt.DoesNotExist:

            return Response(
                {
                    "error":
                    "Receipt not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        serializer = ReceiptSerializer(
            receipt,
            data=request.data,
            partial=True
        )


        if serializer.is_valid():

            serializer.save()


            return Response(
                {
                    "message":
                    "Receipt updated successfully",

                    "receipt":
                    serializer.data
                }
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



    # ============================
    # DELETE RECEIPT
    # ============================

    def delete(self, request, pk):

        try:

            receipt = Receipt.objects.get(
                pk=pk
            )


        except Receipt.DoesNotExist:

            return Response(
                {
                    "error":
                    "Receipt not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        receipt.delete()


        return Response(
            {
                "message":
                "Receipt deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        )
# =====================================================
# SUPPLIER CRUD (UPGRADED)
# =====================================================

class SupplierAPIView(APIView):

    permission_classes = [IsAuthenticated]


    # ============================
    # GET ALL / GET SINGLE
    # ============================
    def get(self, request, pk=None):

        if pk:
            try:
                supplier = Supplier.objects.get(pk=pk)

            except Supplier.DoesNotExist:
                return Response(
                    {
                        "error": "Supplier not found"
                    },
                    status=status.HTTP_404_NOT_FOUND
                )

            return Response(
                SupplierSerializer(supplier).data
            )


        suppliers = Supplier.objects.all()

        return Response(
            SupplierSerializer(
                suppliers,
                many=True
            ).data
        )


    # ============================
    # CREATE SUPPLIER
    # ============================
    def post(self, request):

        serializer = SupplierSerializer(
            data=request.data
        )


        if serializer.is_valid():

            supplier = serializer.save()


            return Response(
                {
                    "message": "Supplier created successfully",
                    "supplier": SupplierSerializer(
                        supplier
                    ).data
                },
                status=status.HTTP_201_CREATED
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



    # ============================
    # UPDATE SUPPLIER
    # ============================
    def put(self, request, pk):

        try:
            supplier = Supplier.objects.get(
                pk=pk
            )

        except Supplier.DoesNotExist:
            return Response(
                {
                    "error": "Supplier not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        serializer = SupplierSerializer(
            supplier,
            data=request.data,
            partial=True
        )


        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "message": "Supplier updated successfully",
                    "supplier": serializer.data
                }
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



    # ============================
    # DELETE SUPPLIER
    # ============================
    def delete(self, request, pk):

        try:
            supplier = Supplier.objects.get(
                pk=pk
            )

        except Supplier.DoesNotExist:
            return Response(
                {
                    "error": "Supplier not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        supplier.delete()


        return Response(
            {
                "message": "Supplier deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        )



# =====================================================
# HOTEL CRUD (UPGRADED)
# =====================================================

class HotelAPIView(APIView):

    permission_classes = [IsAuthenticated]


    # ============================
    # GET ALL / GET SINGLE
    # ============================
    def get(self, request, pk=None):

        if pk:

            try:
                hotel = Hotel.objects.get(
                    pk=pk
                )

            except Hotel.DoesNotExist:

                return Response(
                    {
                        "error": "Hotel not found"
                    },
                    status=status.HTTP_404_NOT_FOUND
                )


            return Response(
                HotelSerializer(hotel).data
            )


        hotels = Hotel.objects.all()


        return Response(
            HotelSerializer(
                hotels,
                many=True
            ).data
        )



    # ============================
    # CREATE HOTEL
    # ============================
    def post(self, request):

        serializer = HotelSerializer(
            data=request.data
        )


        if serializer.is_valid():

            hotel = serializer.save()


            return Response(
                {
                    "message": "Hotel created successfully",
                    "hotel": HotelSerializer(
                        hotel
                    ).data
                },
                status=status.HTTP_201_CREATED
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



    # ============================
    # UPDATE HOTEL
    # ============================
    def put(self, request, pk):

        try:
            hotel = Hotel.objects.get(
                pk=pk
            )


        except Hotel.DoesNotExist:

            return Response(
                {
                    "error": "Hotel not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )



        serializer = HotelSerializer(
            hotel,
            data=request.data,
            partial=True
        )


        if serializer.is_valid():

            serializer.save()


            return Response(
                {
                    "message": "Hotel updated successfully",
                    "hotel": serializer.data
                }
            )



        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



    # ============================
    # DELETE HOTEL
    # ============================
    def delete(self, request, pk):

        try:
            hotel = Hotel.objects.get(
                pk=pk
            )

        except Hotel.DoesNotExist:

            return Response(
                {
                    "error": "Hotel not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        hotel.delete()


        return Response(
            {
                "message": "Hotel deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        )

# =====================================================
# HOTEL CRUD
# =====================================================

class HotelAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = Hotel.objects.get(pk=pk)
            return Response(HotelSerializer(obj).data)

        return Response(HotelSerializer(Hotel.objects.all(), many=True).data)

    def post(self, request):
        serializer = HotelSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = Hotel.objects.get(pk=pk)

        serializer = HotelSerializer(obj, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        Hotel.objects.get(pk=pk).delete()
        return Response({"message": "Hotel deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
# ROOM CRUD (NEW)
# =====================================================

class RoomAPIView(APIView):


    # ==========================
    # GET ROOMS
    # ==========================

    def get(self, request, pk=None):

        user = request.user


        # get single room
        if pk:

            room = get_object_or_404(
                Room,
                id=pk,
                hotel__user=user
            )


            serializer = RoomSerializer(room)

            return Response(serializer.data)



        # get logged in hotel's rooms

        rooms = Room.objects.filter(
            hotel__user=user
        )


        serializer = RoomSerializer(
            rooms,
            many=True
        )


        return Response(serializer.data)






    # ==========================
    # CREATE ROOM
    # ==========================

    def post(self, request):


        serializer = RoomSerializer(
            data=request.data
        )


        if serializer.is_valid():


            hotel = request.user.hotel


            serializer.save(
                hotel=hotel
            )


            return Response(

                serializer.data,

                status=status.HTTP_201_CREATED

            )



        return Response(

            serializer.errors,

            status=status.HTTP_400_BAD_REQUEST

        )







    # ==========================
    # UPDATE ROOM
    # ==========================

    def put(self, request, pk):


        room = get_object_or_404(

            Room,

            id=pk,

            hotel__user=request.user

        )



        serializer = RoomSerializer(

            room,

            data=request.data,

            partial=True

        )



        if serializer.is_valid():


            serializer.save()


            return Response(

                serializer.data

            )



        return Response(

            serializer.errors,

            status=status.HTTP_400_BAD_REQUEST

        )







    # ==========================
    # DELETE ROOM
    # ==========================

    def delete(self, request, pk):


        room = get_object_or_404(

            Room,

            id=pk,

            hotel__user=request.user

        )


        room.delete()



        return Response(

            {
                "message":"Room deleted successfully"
            },

            status=status.HTTP_204_NO_CONTENT

        )

class HotelSupplierReceiptAPIView(APIView):


    def get(self, request):

        receipts = Receipt.objects.filter(
            hotel__user=request.user
        ).select_related(
            "supplier"
        )


        serializer = ReceiptSerializer(
            receipts,
            many=True
        )


        return Response(serializer.data)
    
# =====================================================
# GUEST CRUD (NEW)
# =====================================================

class GuestAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = Guest.objects.get(pk=pk)
            return Response(GuestSerializer(obj).data)

        return Response(GuestSerializer(Guest.objects.all(), many=True).data)

    def post(self, request):
        serializer = GuestSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = Guest.objects.get(pk=pk)

        serializer = GuestSerializer(obj, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        Guest.objects.get(pk=pk).delete()
        return Response({"message": "Guest deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
# SUPPLIER CRUD
# =====================================================

class SupplierAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = Supplier.objects.get(pk=pk)
            return Response(SupplierSerializer(obj).data)

        return Response(SupplierSerializer(Supplier.objects.all(), many=True).data)

    def post(self, request):
        serializer = SupplierSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = Supplier.objects.get(pk=pk)

        serializer = SupplierSerializer(obj, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        Supplier.objects.get(pk=pk).delete()
        return Response({"message": "Supplier deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
# ITEM CRUD
# =====================================================

class ItemAPIView(APIView):

    permission_classes = [IsAuthenticated]


    # ============================
    # GET ITEMS
    # ============================
    def get(self, request, pk=None):

        if pk:
            try:
                item = Item.objects.get(
                    pk=pk
                )

            except Item.DoesNotExist:
                return Response(
                    {
                        "error": "Item not found"
                    },
                    status=status.HTTP_404_NOT_FOUND
                )

            return Response(
                ItemSerializer(item).data
            )


        # Supplier sees only own items
        if hasattr(request.user, "supplier"):

            items = Item.objects.filter(
                supplier=request.user.supplier
            )

        else:
            items = Item.objects.all()


        return Response(
            ItemSerializer(
                items,
                many=True
            ).data
        )



    # ============================
    # CREATE ITEM
    # ============================
    def post(self, request):

        try:

            supplier = Supplier.objects.get(
                user=request.user
            )


        except Supplier.DoesNotExist:

            return Response(
                {
                    "error":
                    "Supplier profile not found. Contact administrator."
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        serializer = ItemSerializer(
            data=request.data
        )


        if serializer.is_valid():

            item = serializer.save(
                supplier=supplier
            )


            return Response(
                {
                    "message":
                    "Item created successfully",

                    "item":
                    ItemSerializer(item).data
                },
                status=status.HTTP_201_CREATED
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



    # ============================
    # UPDATE ITEM
    # ============================
    def put(self, request, pk):

        try:

            item = Item.objects.get(
                pk=pk
            )

        except Item.DoesNotExist:

            return Response(
                {
                    "error":"Item not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        serializer = ItemSerializer(
            item,
            data=request.data,
            partial=True
        )


        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "message":
                    "Item updated successfully",

                    "item":
                    serializer.data
                }
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



    # ============================
    # DELETE ITEM
    # ============================
    def delete(self, request, pk):

        try:

            item = Item.objects.get(
                pk=pk
            )

        except Item.DoesNotExist:

            return Response(
                {
                    "error":"Item not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        item.delete()


        return Response(
            {
                "message":
                "Item deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        )

      



# =====================================================
# RECEIPT ITEM CRUD (NEW)
# =====================================================

class ReceiptItemAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = ReceiptItem.objects.get(pk=pk)
            return Response(ReceiptItemSerializer(obj).data)

        return Response(ReceiptItemSerializer(ReceiptItem.objects.all(), many=True).data)

    def post(self, request):
        serializer = ReceiptItemSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = ReceiptItem.objects.get(pk=pk)

        serializer = ReceiptItemSerializer(obj, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        ReceiptItem.objects.get(pk=pk).delete()
        return Response({"message": "Receipt item deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
# TAX RETURN CRUD
# =====================================================

class TaxReturnAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = TaxReturn.objects.get(pk=pk)
            return Response(TaxReturnSerializer(obj).data)

        return Response(TaxReturnSerializer(TaxReturn.objects.all(), many=True).data)

    def post(self, request):

        serializer = TaxReturnSerializer(
            data=request.data
        )


        if serializer.is_valid():

            serializer.save(
                hotel=request.user.hotel
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def put(self, request, pk):

        try:
            tax_return = TaxReturn.objects.get(pk=pk)

        except TaxReturn.DoesNotExist:

            return Response(
                {"error":"Tax return not found"},
                status=status.HTTP_404_NOT_FOUND
            )



        new_status = request.data.get("status")



        if new_status not in [
            "SUBMITTED",
            "UNDER_REVIEW",
            "APPROVED",
            "REJECTED"
        ]:

            return Response(
                {
                    "error":"Invalid status"
                },
                status=status.HTTP_400_BAD_REQUEST
            )



        tax_return.status = new_status

        tax_return.save()



        return Response(

            TaxReturnSerializer(tax_return).data

        )

    def delete(self, request, pk):
        TaxReturn.objects.get(pk=pk).delete()
        return Response({"message": "Tax Return deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
# RETURN VERIFICATION CRUD
# =====================================================

class ReturnVerificationAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = ReturnVerification.objects.get(pk=pk)
            return Response(ReturnVerificationSerializer(obj).data)

        return Response(ReturnVerificationSerializer(ReturnVerification.objects.all(), many=True).data)

    def post(self, request):
        serializer = ReturnVerificationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = ReturnVerification.objects.get(pk=pk)

        serializer = ReturnVerificationSerializer(obj, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        ReturnVerification.objects.get(pk=pk).delete()
        return Response({"message": "Deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
# FRAUD CHECK CRUD
# =====================================================

class FraudCheckAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = FraudCheck.objects.get(pk=pk)
            return Response(FraudCheckSerializer(obj).data)

        return Response(FraudCheckSerializer(FraudCheck.objects.all(), many=True).data)

    def post(self, request):
        serializer = FraudCheckSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = FraudCheck.objects.get(pk=pk)

        serializer = FraudCheckSerializer(obj, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        FraudCheck.objects.get(pk=pk).delete()
        return Response({"message": "Deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
# CONTROL NUMBER CRUD
# =====================================================

class ControlNumberAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = ControlNumber.objects.get(pk=pk)
            return Response(ControlNumberSerializer(obj).data)

        return Response(ControlNumberSerializer(ControlNumber.objects.all(), many=True).data)

    def post(self, request):
        serializer = ControlNumberSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = ControlNumber.objects.get(pk=pk)

        serializer = ControlNumberSerializer(obj, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        ControlNumber.objects.get(pk=pk).delete()
        return Response({"message": "Deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
# PAYMENT CRUD
# =====================================================

class PaymentAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = Payment.objects.get(pk=pk)
            return Response(PaymentSerializer(obj).data)

        return Response(PaymentSerializer(Payment.objects.all(), many=True).data)

    def post(self, request):
        serializer = PaymentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):

        try:
            payment = Payment.objects.get(pk=pk)

        except Payment.DoesNotExist:

            return Response(
                {
                    "error": "Payment not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        new_status = request.data.get("status")


        if new_status not in [
            "PENDING",
            "PAID",
            "FAILED"
        ]:

            return Response(
                {
                    "error":
                    "Invalid payment status"
                },
                status=status.HTTP_400_BAD_REQUEST
            )



        payment.status = new_status

        payment.save()



        return Response(
            {
                "message":
                "Payment status updated successfully",

                "payment":
                PaymentSerializer(payment).data
            }
        )

    def delete(self, request, pk):
        Payment.objects.get(pk=pk).delete()
        return Response({"message": "Deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
# PENALTY CRUD
# =====================================================

class PenaltyAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = Penalty.objects.get(pk=pk)
            return Response(PenaltySerializer(obj).data)

        return Response(PenaltySerializer(Penalty.objects.all(), many=True).data)

    def post(self, request):
        serializer = PenaltySerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = Penalty.objects.get(pk=pk)

        serializer = PenaltySerializer(obj, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        Penalty.objects.get(pk=pk).delete()
        return Response({"message": "Deleted"}, status=status.HTTP_204_NO_CONTENT)


# =====================================================
# AUDIT LOG CRUD
# =====================================================

class AuditLogAPIView(APIView):

    def get(self, request, pk=None):
        if pk:
            obj = AuditLog.objects.get(pk=pk)
            return Response(AuditLogSerializer(obj).data)

        return Response(AuditLogSerializer(AuditLog.objects.all(), many=True).data)

    def post(self, request):
        serializer = AuditLogSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        obj = AuditLog.objects.get(pk=pk)

        serializer = AuditLogSerializer(obj, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        AuditLog.objects.get(pk=pk).delete()
        return Response({"message": "Deleted"}, status=status.HTTP_204_NO_CONTENT)
    
class LoginAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():
            return Response(serializer.validated_data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)