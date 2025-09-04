from rest_framework import generics, permissions
from .models import Product
from rest_framework import viewsets
from .serializers import ProductSerializer

# Foydalanuvchi uchun o'z mahsulotlarini ko'rish
class UserProductList(generics.ListCreateAPIView):
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Product.objects.filter(baker=self.request.user)

    def perform_create(self, serializer):
        serializer.save(baker=self.request.user)


# Admin yoki baker barcha mahsulotlarni ko'rishi
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]
