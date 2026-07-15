from django.db import models
from django.contrib.auth.models import AbstractUser

# =====================================================
# USER
# =====================================================

class User(AbstractUser):

    ROLE_CHOICES = (
        ('ADMIN', 'Super Admin'),
        ('OFFICER', 'Tax Officer'),
        ('HOTEL', 'Hotel Taxpayer'),
        ('SUPPLIER', 'Supplier'),
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.username


# =====================================================
# HOTEL
# =====================================================

class Hotel(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='hotel'
    )

    hotel_name = models.CharField(
        max_length=255
    )

    tin_number = models.CharField(
        max_length=100,
        unique=True
    )

    address = models.TextField()

    contact = models.CharField(
        max_length=100
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.hotel_name


# =====================================================
# ROOM MANAGEMENT
# =====================================================

class Room(models.Model):

    STATUS_CHOICES = (
        ('AVAILABLE', 'Available'),
        ('OCCUPIED', 'Occupied'),
        ('MAINTENANCE', 'Maintenance'),
    )

    hotel = models.ForeignKey(
        Hotel,
        on_delete=models.CASCADE,
        related_name='rooms'
    )

    room_number = models.CharField(
        max_length=20
    )

    room_type = models.CharField(
        max_length=100
    )

    price_per_night = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='AVAILABLE'
    )

    def __str__(self):
        return f"{self.hotel.hotel_name} - {self.room_number}"


# =====================================================
# GUEST MANAGEMENT
# =====================================================

class Guest(models.Model):

    STATUS_CHOICES = (
        ('CHECKED_IN', 'Checked In'),
        ('CHECKED_OUT', 'Checked Out'),
    )

    hotel = models.ForeignKey(
        Hotel,
        on_delete=models.CASCADE,
        related_name='guests'
    )

    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name='guests'
    )

    guest_name = models.CharField(
        max_length=255
    )

    check_in = models.DateField()

    check_out = models.DateField()

    number_of_guests = models.PositiveIntegerField()

    amount_spent = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='CHECKED_IN'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.guest_name


# =====================================================
# SUPPLIER
# =====================================================

class Supplier(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='supplier'
    )

    supplier_name = models.CharField(
        max_length=255
    )

    tin_number = models.CharField(
        max_length=100,
        unique=True
    )

    address = models.TextField()

    contact = models.CharField(
        max_length=100
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.supplier_name


# =====================================================
# SUPPLIER ITEMS
# =====================================================

class Item(models.Model):

    CATEGORY_CHOICES = (
        ('FOOD', 'Food'),
        ('BEVERAGE', 'Beverage'),
        ('CLEANING', 'Cleaning'),
        ('FURNITURE', 'Furniture'),
        ('ELECTRONICS', 'Electronics'),
        ('OTHER', 'Other'),
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        related_name='items'
    )

    item_code = models.CharField(
        max_length=50,
        unique=True
    )

    item_name = models.CharField(
        max_length=255
    )

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    unit_price = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.item_name
    
# =====================================================
# RECEIPTS
# =====================================================

class Receipt(models.Model):

    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('VERIFIED', 'Verified'),
        ('REJECTED', 'Rejected'),
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        related_name='receipts'
    )

    hotel = models.ForeignKey(
        Hotel,
        on_delete=models.CASCADE,
        related_name='receipts'
    )

    receipt_number = models.CharField(
        max_length=100,
        unique=True
    )

    receipt_date = models.DateField()

    receipt_file = models.FileField(
        upload_to='receipts/'
    )

    total_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.receipt_number


# =====================================================
# RECEIPT ITEMS
# =====================================================

class ReceiptItem(models.Model):

    receipt = models.ForeignKey(
        Receipt,
        on_delete=models.CASCADE,
        related_name='items'
    )

    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name='receipt_items'
    )

    quantity = models.PositiveIntegerField()

    unit_price = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    total_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.receipt.receipt_number} - {self.item.item_name}"


# =====================================================
# TAX RETURNS
# =====================================================

class TaxReturn(models.Model):

    STATUS_CHOICES = (
        ('SUBMITTED', 'Submitted'),
        ('UNDER_REVIEW', 'Under Review'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    hotel = models.ForeignKey(
        Hotel,
        on_delete=models.CASCADE,
        related_name='tax_returns'
    )

    tax_period = models.CharField(
        max_length=50
    )

    total_sales = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    taxable_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    tax_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=10
    )

    declared_tax = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    document = models.FileField(
        upload_to='tax_returns/'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='SUBMITTED'
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.hotel.hotel_name} - {self.tax_period}"


# =====================================================
# RETURN VERIFICATION
# =====================================================

class ReturnVerification(models.Model):

    DECISION_CHOICES = (
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
        ('FLAGGED', 'Flagged'),
    )

    tax_return = models.ForeignKey(
        TaxReturn,
        on_delete=models.CASCADE,
        related_name='verifications'
    )

    officer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='return_verifications'
    )

    decision = models.CharField(
        max_length=20,
        choices=DECISION_CHOICES
    )

    remarks = models.TextField()

    verified_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.tax_return.id} - {self.decision}"
    
# =====================================================
# FRAUD CHECK
# =====================================================

class FraudCheck(models.Model):

    STATUS_CHOICES = (
        ('LOW', 'Low Risk'),
        ('MEDIUM', 'Medium Risk'),
        ('HIGH', 'High Risk'),
    )

    receipt = models.ForeignKey(
        Receipt,
        on_delete=models.CASCADE,
        related_name='fraud_checks'
    )

    officer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='fraud_checks'
    )

    fraud_type = models.CharField(
        max_length=100
    )

    description = models.TextField()

    risk_level = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='LOW'
    )

    detected_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.fraud_type


# =====================================================
# CONTROL NUMBER
# =====================================================

class ControlNumber(models.Model):

    STATUS_CHOICES = (
        ('ACTIVE', 'Active'),
        ('PAID', 'Paid'),
        ('EXPIRED', 'Expired'),
    )

    tax_return = models.OneToOneField(
        TaxReturn,
        on_delete=models.CASCADE,
        related_name='control_number'
    )

    control_number = models.CharField(
        max_length=100,
        unique=True
    )

    amount_due = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    due_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    generated_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.control_number


# =====================================================
# PAYMENT
# =====================================================

class Payment(models.Model):

    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('PAID', 'Paid'),
        ('FAILED', 'Failed'),
    )

    control_number = models.ForeignKey(
        ControlNumber,
        on_delete=models.CASCADE,
        related_name='payments'
    )

    amount_paid = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    payment_reference = models.CharField(
        max_length=100
    )

    payment_date = models.DateTimeField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.payment_reference


# =====================================================
# PENALTY
# =====================================================

class Penalty(models.Model):

    STATUS_CHOICES = (
        ('UNPAID', 'Unpaid'),
        ('PAID', 'Paid'),
    )

    control_number = models.ForeignKey(
        ControlNumber,
        on_delete=models.CASCADE,
        related_name='penalties'
    )

    penalty_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    reason = models.CharField(
        max_length=255
    )

    percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='UNPAID'
    )

    applied_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.penalty_amount}"


# =====================================================
# AUDIT LOG
# =====================================================

class AuditLog(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='audit_logs'
    )

    action = models.CharField(
        max_length=255
    )

    entity_name = models.CharField(
        max_length=100
    )

    entity_id = models.BigIntegerField()

    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True
    )

    action_time = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.action}"