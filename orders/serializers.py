from rest_framework import serializers
from .models import Order
from products.models import Product
from users.models import User

class OrderSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.username', read_only=True)
    baker_name = serializers.CharField(source='baker.username', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'customer', 'customer_name', 'baker', 'baker_name',
            'product', 'product_name', 'product_type', 'subtype', 'size',
            'preparation_time', 'status', 'status_display', 'price', 'created_at'
        ]
        read_only_fields = ['status', 'price', 'created_at']
