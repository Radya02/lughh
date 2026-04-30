from django.contrib import admin
from .models import Product, Cart, CartItem


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'product_id', 'price', 'amount')
    search_fields = ('title', 'product_id')
    list_filter  = ('price',)
    ordering     = ('title',)


class CartItemInline(admin.TabularInline):
    model  = CartItem
    extra  = 0
    readonly_fields = ('get_subtotal',)

    @admin.display(description='Subtotal')
    def get_subtotal(self, obj):
        return obj.get_subtotal()

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display    = ('user', 'get_total', 'created_at')
    readonly_fields = ('created_at',)
    inlines         = [CartItemInline]

    @admin.display(description='Total')
    def get_total(self, obj):
        return obj.get_total()