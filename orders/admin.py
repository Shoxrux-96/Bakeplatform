from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer',
        'baker',
        'product',
        'product_type',
        'subtype',
        'size',
        'preparation_time',
        'status',
        'price',
        'created_at'
    )
    list_filter = ('status', 'product_type', 'size', 'baker')
    search_fields = ('customer__username', 'baker__username', 'product__name')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
