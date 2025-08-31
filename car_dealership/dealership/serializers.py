from rest_framework import serializers
from .models import Brand, CarModel, Car, Customer, TestDrive, Order


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = '__all__'


class CarModelSerializer(serializers.ModelSerializer):
    brand_name = serializers.CharField(source='brand.name', read_only=True)

    class Meta:
        model = CarModel
        fields = '__all__'
        read_only_fields = ('brand_name',)


class CarSerializer(serializers.ModelSerializer):
    model_name = serializers.CharField(source='model.name', read_only=True)
    brand_name = serializers.CharField(source='model.brand.name', read_only=True)
    full_name = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Car
        fields = '__all__'
        read_only_fields = ('model_name', 'brand_name', 'full_name', 'created_at', 'updated_at')

    def get_full_name(self, obj):
        return f"{obj.model.brand.name} {obj.model.name} {obj.year}"


class CustomerSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Customer
        fields = '__all__'
        read_only_fields = ('created_at', 'full_name')

    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"


class TestDriveSerializer(serializers.ModelSerializer):
    car_info = serializers.CharField(source='car.__str__', read_only=True)
    customer_name = serializers.CharField(source='customer.__str__', read_only=True)

    class Meta:
        model = TestDrive
        fields = '__all__'
        read_only_fields = ('car_info', 'customer_name', 'created_at')


class OrderSerializer(serializers.ModelSerializer):
    car_info = serializers.CharField(source='car.__str__', read_only=True)
    customer_name = serializers.CharField(source='customer.__str__', read_only=True)

    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ('car_info', 'customer_name', 'order_date')