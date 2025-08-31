from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('dealership.urls')),  # Включаем URLs из приложения dealership
    path('api/', include('dealership.urls')),  # API endpoints
    path('api-auth/', include('rest_framework.urls')),
]

# Для обслуживания медиафайлов во время разработки
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)