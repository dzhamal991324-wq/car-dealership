from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import HomeView, CarListView, BrandListView

router = DefaultRouter()
router.register(r'brands', views.BrandViewSet)
router.register(r'car-models', views.CarModelViewSet)
router.register(r'cars', views.CarViewSet)
router.register(r'customers', views.CustomerViewSet)
router.register(r'test-drives', views.TestDriveViewSet)
router.register(r'orders', views.OrderViewSet)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('cars/', CarListView.as_view(), name='car_list'),
    path('brands/', BrandListView.as_view(), name='brand_list'),
    path('api/', include(router.urls)),  # API routes
    path('api-auth/', include('rest_framework.urls')),
]