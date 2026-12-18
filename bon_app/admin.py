# Register your models here.
from django.contrib import admin
from bon_app.models import Product,Category,ThumbnailImages,CartItem,Order,OrderItems,Payment
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ThumbnailImages)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItems)
admin.site.register(Payment)