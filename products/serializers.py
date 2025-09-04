from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    baker = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'name', 'product_type', 'subtype', 'size', 'description', 'price', 'baker']
