from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Product(models.Model):
    # Mahsulot nomi
    name = models.CharField(max_length=255)

    # Mahsulot turi
    PRODUCT_TYPE_CHOICES = [
        ('cake', 'Tort'),
        ('pastry', 'Pirojniy'),
        ('bread', 'Non'),
    ]
    product_type = models.CharField(max_length=20, choices=PRODUCT_TYPE_CHOICES)

    # Sub-turi
    CAKE_SUBTYPE_CHOICES = [
        ('cream', 'Qaymoqli'),
        ('chocolate', 'Shokoladli'),
        ('fruit', 'Mevali'),
        ('all', 'Barchasi')
    ]
    PASTRY_SUBTYPE_CHOICES = [
        ('type1', 'Pirojniy turi 1'),
        ('type2', 'Pirojniy turi 2'),
        ('type3', 'Pirojniy turi 3'),
    ]
    BREAD_SUBTYPE_CHOICES = [
        ('type1', 'Non turi 1'),
        ('type2', 'Non turi 2'),
        ('type3', 'Non turi 3'),
    ]

    # Dynamic tanlash uchun
    subtype = models.CharField(max_length=20, blank=True)

    # O'lcham
    SIZE_CHOICES = [
        ('small', '2-4 kichik'),
        ('medium', '5-8 o\'rta'),
        ('large', '9-12 katta'),
    ]
    size = models.CharField(max_length=10, choices=SIZE_CHOICES)

    # Tavsif va narx
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    # Baker (avtomatik biriktiriladi)
    baker = models.ForeignKey(User, on_delete=models.CASCADE, related_name='products')

    def save(self, *args, **kwargs):
        # subtype tanlashni product_type ga bog'lab qo'yish
        if self.product_type == 'cake' and self.subtype not in dict(self.CAKE_SUBTYPE_CHOICES):
            self.subtype = 'all'
        elif self.product_type == 'pastry' and self.subtype not in dict(self.PASTRY_SUBTYPE_CHOICES):
            self.subtype = 'type1'
        elif self.product_type == 'bread' and self.subtype not in dict(self.BREAD_SUBTYPE_CHOICES):
            self.subtype = 'type1'
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.get_product_type_display()})"
