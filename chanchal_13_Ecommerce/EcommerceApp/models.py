from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator

# Create your models here.

class AuthUser(AbstractUser):
    
    USER_TYPES = (
        ('admin', 'admin'),
        ('customer', 'customer'),
    )

    display_name = models.CharField(max_length=100, null=True)
    user_type = models.CharField(max_length=20, choices=USER_TYPES, null=True)

    def __str__(self):
        return f'{self.username}'


class AdminProfile(models.Model):

    user = models.OneToOneField(AuthUser, on_delete=models.CASCADE, related_name='admin_profile')
    store_name = models.CharField(max_length=150, null=True)
    store_address = models.CharField(max_length=255, null=True)
    store_phone = models.CharField(max_length=20, null=True)

    def __str__(self):
        return f'{self.store_name}'


class CustomerProfile(models.Model):

    user = models.OneToOneField(AuthUser, on_delete=models.CASCADE, related_name='customer_profile')
    address = models.CharField(max_length=255, null=True)
    phone = models.CharField(max_length=20, null=True)

    def __str__(self):
        return f'{self.user.username}'


class CategoryModel(models.Model):

    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(null=True)

    def __str__(self):
        return f'{self.name}'


class ProductModel(models.Model):

    created_by = models.ForeignKey(AuthUser, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=150, null=True)
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE, related_name='products')
    price = models.FloatField(null=True)
    stock = models.PositiveIntegerField(default=0)
    description = models.TextField(null=True)
    image = models.ImageField(upload_to='media/products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def average_rating(self):
        reviews = self.reviews.all()
        if not reviews.exists():
            return 0.0
        return round(sum(review.rating for review in reviews) / reviews.count(), 1)

    def __str__(self):
        return f'{self.name}'


class OrderModel(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ('cod', 'Cash on Delivery'),
        ('card', 'Credit/Debit Card'),
        ('mobile_banking', 'Mobile Banking'),
    ]
    PAYMENT_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('Accepted', 'Accepted'),
        ('Processing', 'Processing'),
        ('Delivered', 'Delivered'),
        ('failed', 'Failed'),
    ]

    customer = models.ForeignKey(AuthUser, on_delete=models.CASCADE, related_name='orders')
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE, related_name='orders')
    quantity = models.PositiveIntegerField(default=1)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    transaction_details = models.CharField(max_length=255, blank=True, null=True)
    payment_status = models.CharField(max_length=10, choices=PAYMENT_STATUS_CHOICES, default='pending')
    order_date = models.DateTimeField(auto_now_add=True)

    def total_price(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f'{self.product.name} x {self.quantity}'


class ReviewModel(models.Model):

    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE, related_name='reviews')
    customer = models.ForeignKey(AuthUser, on_delete=models.CASCADE, related_name='reviews')
    review = models.CharField(max_length=200, null=True)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.product.name} - {self.review}'
