from django.db import models
from users.models import User
from products.models import Product

class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Jarayonda'),
        ('accepted', 'Qabul qilindi'),
        ('rejected', 'Rad etildi'),
        ('ready', 'Tayyorlandi'),
    )

    PRODUCT_TYPE_CHOICES = (
        ('cake', 'Tort'),
        ('pastry', 'Pirojniy'),
        ('bread', 'Non'),
    )

    CAKE_TYPE_CHOICES = (
        ('fruits', 'Mevali'),
        ('cream', 'Qaymoqli'),
        ('chocolate', 'Shokoladli'),
        ('all', 'Barchasi'),
    )

    PASTRY_TYPE_CHOICES = (
        ('type1', 'Turi 1'),
        ('type2', 'Turi 2'),
        ('type3', 'Turi 3'),
    )

    BREAD_TYPE_CHOICES = (
        ('type1', 'Turi 1'),
        ('type2', 'Turi 2'),
        ('type3', 'Turi 3'),
    )

    SIZE_CHOICES = (
        ('small', '2-4 kishilik'),
        ('medium', '5-8 kishilik'),
        ('large', '9-12 kishilik'),
    )

    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    baker = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_orders', null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, blank=True)

    # 1-usul
    product_type = models.CharField(max_length=20, choices=PRODUCT_TYPE_CHOICES, blank=True, null=True)
    subtype = models.CharField(max_length=20, blank=True, null=True)
    size = models.CharField(max_length=10, choices=SIZE_CHOICES, blank=True, null=True)
    preparation_time = models.CharField(max_length=100, blank=True, null=True)

    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - {self.get_status_display()}"
