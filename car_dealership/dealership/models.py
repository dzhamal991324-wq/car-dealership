from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True)
    country = models.CharField(max_length=100)
    founded_year = models.IntegerField(
        validators=[MinValueValidator(1886), MaxValueValidator(2024)]
    )
    description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='brands/logos/', null=True, blank=True)

    def __str__(self):
        return self.name

    @property
    def models_count(self):
        return self.models.count()
    class Meta:
        ordering = ['name']


class CarModel(models.Model):
    BODY_TYPES = [
        ('SEDAN', 'Седан'),
        ('HATCHBACK', 'Хэтчбек'),
        ('SUV', 'Внедорожник'),
        ('COUPE', 'Купе'),
        ('CONVERTIBLE', 'Кабриолет'),
        ('WAGON', 'Универсал'),
        ('MINIVAN', 'Минивэн'),
        ('PICKUP', 'Пикап'),
    ]

    FUEL_TYPES = [
        ('GASOLINE', 'Бензин'),
        ('DIESEL', 'Дизель'),
        ('ELECTRIC', 'Электрический'),
        ('HYBRID', 'Гибрид'),
    ]

    TRANSMISSION_TYPES = [
        ('MANUAL', 'Механическая'),
        ('AUTOMATIC', 'Автоматическая'),
        ('CVT', 'Вариатор'),
        ('SEMI_AUTOMATIC', 'Полуавтоматическая'),
    ]

    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='models')
    name = models.CharField(max_length=100)
    body_type = models.CharField(max_length=20, choices=BODY_TYPES)
    fuel_type = models.CharField(max_length=20, choices=FUEL_TYPES)
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_TYPES)
    engine_size = models.DecimalField(max_digits=3, decimal_places=1)  # в литрах
    horsepower = models.IntegerField()
    production_year = models.IntegerField(
        validators=[MinValueValidator(1990), MaxValueValidator(2024)]
    )
    seats = models.IntegerField(validators=[MinValueValidator(2), MaxValueValidator(9)])

    def __str__(self):
        return f"{self.brand.name} {self.name}"

    class Meta:
        ordering = ['brand__name', 'name']
        unique_together = ['brand', 'name']


class Car(models.Model):
    CONDITION_CHOICES = [
        ('NEW', 'Новый'),
        ('USED', 'Б/У'),
        ('DEMO', 'Демо'),
    ]

    model = models.ForeignKey(CarModel, on_delete=models.CASCADE, related_name='cars')
    vin = models.CharField(max_length=17, unique=True)  # VIN номер
    color = models.CharField(max_length=50)
    mileage = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    price = models.DecimalField(max_digits=12, decimal_places=2)
    condition = models.CharField(max_length=10, choices=CONDITION_CHOICES)
    year = models.IntegerField(validators=[MinValueValidator(1990), MaxValueValidator(2024)])
    description = models.TextField(blank=True)
    features = models.TextField(blank=True)
    image = models.ImageField(upload_to='cars/images/', null=True, blank=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.model} - {self.color} ({self.year})"

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.brand.name} {self.name}"

class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        ordering = ['last_name', 'first_name']


class TestDrive(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='test_drives')
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='test_drives')
    scheduled_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=[
        ('SCHEDULED', 'Запланирован'),
        ('COMPLETED', 'Завершен'),
        ('CANCELLED', 'Отменен'),
    ], default='SCHEDULED')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Test Drive: {self.customer} - {self.car}"

    class Meta:
        ordering = ['-scheduled_date']


class Order(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'В обработке'),
        ('CONFIRMED', 'Подтвержден'),
        ('DELIVERED', 'Доставлен'),
        ('CANCELLED', 'Отменен'),
    ]

    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='orders')
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    total_price = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    order_date = models.DateTimeField(auto_now_add=True)
    delivery_date = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Order #{self.id} - {self.customer}"

    class Meta:
        ordering = ['-order_date']