from django.contrib import admin
from .models import Brand, CarModel, Car, Customer, TestDrive, Order

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'country', 'founded_year']
    list_filter = ['country']
    search_fields = ['name']

@admin.register(CarModel)
class CarModelAdmin(admin.ModelAdmin):
    list_display = ['brand', 'name', 'body_type', 'fuel_type']
    list_filter = ['brand', 'body_type', 'fuel_type']
    search_fields = ['name', 'brand__name']

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['model', 'year', 'color', 'price', 'is_available']
    list_filter = ['model__brand', 'year', 'condition', 'is_available']
    search_fields = ['model__name', 'vin', 'color']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'phone']
    search_fields = ['first_name', 'last_name', 'email']
    readonly_fields = ['created_at']

@admin.register(TestDrive)
class TestDriveAdmin(admin.ModelAdmin):
    list_display = ['customer', 'car', 'scheduled_date', 'status']
    list_filter = ['status', 'scheduled_date']
    readonly_fields = ['created_at']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['customer', 'car', 'total_price', 'status', 'order_date']
    list_filter = ['status', 'order_date']
    readonly_fields = ['order_date']