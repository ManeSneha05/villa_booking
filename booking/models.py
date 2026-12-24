
from django.db import models


class Villa(models.Model):
    villa_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='villa_images/', blank=True, null=True)

    def __str__(self):
        return self.villa_name


class Booking(models.Model):
    customer_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    villa = models.ForeignKey(Villa, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    guests = models.PositiveIntegerField()
    booking_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name

class Feedback(models.Model):
    customer_name = models.CharField(max_length=100)
    email = models.EmailField()
    villa = models.ForeignKey(
        Villa,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    rating = models.PositiveIntegerField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name

class Feedback(models.Model):
    customer_name = models.CharField(max_length=100)
    email = models.EmailField()
    villa = models.ForeignKey(
        Villa,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    rating = models.PositiveIntegerField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name

class ContactEnquiry(models.Model):
    customer_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name
