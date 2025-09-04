from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'product_type', 'subtype', 'size', 'price', 'baker')
    list_filter = ('product_type', 'subtype', 'size', 'baker')
    search_fields = ('name', 'description', 'baker__username')
    readonly_fields = ('baker',)

    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.baker = request.user  # Admin orqali qo‘shilganda ham baker avtomatik to‘ldiriladi
        super().save_model(request, obj, form, change)
