from django.contrib import admin

from .models import Product, Cart, Order, OrderItem


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "price",
        "category",
        "stock"
    )

    search_fields = (
        "name",
        "category"
    )


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "product",
        "quantity"
    )


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "full_name",
        "payment_method",
        "status",
        "created_at"
    )

    list_filter = (
        "status",
        "payment_method"
    )

    search_fields = (
        "full_name",
        "user__username",
        "phone"
    )


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "product",
        "quantity"
    )