from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Order
from .serializers import OrderSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all().order_by('-created_at')
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_baker:
            # Baker o‘ziga kelgan zakazlarni ko‘radi
            return Order.objects.filter(baker=user).order_by('-created_at')
        else:
            # Foydalanuvchi o‘z buyurtmalarini ko‘radi
            return Order.objects.filter(customer=user).order_by('-created_at')

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAuthenticated])
    def update_status(self, request, pk=None):
        order = self.get_object()
        user = request.user
        data = request.data

        # Baker statusni o‘zgartirishi mumkin
        if user.is_baker:
            new_status = data.get('status')
            price = data.get('price')
            if new_status not in ['accepted', 'rejected', 'ready']:
                return Response({'error': 'Noto‘g‘ri status'}, status=status.HTTP_400_BAD_REQUEST)
            order.status = new_status
            if price:
                order.price = price
            order.save()
            serializer = self.get_serializer(order)
            return Response(serializer.data)

        # Foydalanuvchi statusni faqat 'accepted' bo‘lganda tasdiqlashi mumkin
        elif not user.is_baker and order.status == 'accepted':
            confirm = data.get('confirm')
            if confirm == True:
                order.status = 'ready'
                order.save()
                serializer = self.get_serializer(order)
                return Response(serializer.data)
            else:
                return Response({'error': 'Tasdiqlash kerak'}, status=status.HTTP_400_BAD_REQUEST)

        else:
            return Response({'error': 'Siz statusni o‘zgartira olmaysiz'}, status=status.HTTP_403_FORBIDDEN)
