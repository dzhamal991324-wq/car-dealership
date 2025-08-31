from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Brand, CarModel, Car, Customer, TestDrive, Order
from .serializers import (
    BrandSerializer, CarModelSerializer, CarSerializer,
    CustomerSerializer, TestDriveSerializer, OrderSerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from django.views.generic import View
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.db.models import Q


class HomeView(View):
    def get(self, request, *args, **kwargs):
        car_count = Car.objects.count()
        brand_count = Brand.objects.count()

        return HttpResponse(f"""
        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>AutoElite - Премиум автомобили</title>
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
            <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
            <style>
                body, html {{
                    margin: 0;
                    padding: 0;
                    height: 100%;
                    font-family: 'Arial', sans-serif;
                    overflow: hidden;
                }}

                .hero-section {{
                    background: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)), 
                                url('https://images.unsplash.com/photo-1493238792000-8113da705763?ixlib=rb-4.0.3&auto=format&fit=crop&w=2100&q=80');
                    background-size: cover;
                    background-position: center;
                    background-attachment: fixed;
                    height: 100vh;
                    width: 100vw;
                    color: white;
                    display: flex;
                    flex-direction: column;
                    justify-content: center;
                    align-items: center;
                    position: relative;
                    text-align: center;
                }}

                /* Главный контент по центру */
                .main-content {{
                    position: absolute;
                    top: 50%;
                    left: 50%;
                    transform: translate(-50%, -50%);
                    z-index: 10;
                    width: 100%;
                    padding: 0 20px;
                }}

                .hero-title {{
                    font-size: 4.5rem;
                    font-weight: bold;
                    margin-bottom: 1.5rem;
                    text-shadow: 3px 3px 10px rgba(0,0,0,0.9);
                    letter-spacing: 3px;
                    text-transform: uppercase;
                }}

                .hero-subtitle {{
                    font-size: 1.5rem;
                    margin-bottom: 3rem;
                    text-shadow: 2px 2px 6px rgba(0,0,0,0.8);
                    max-width: 700px;
                    margin-left: auto;
                    margin-right: auto;
                    line-height: 1.6;
                    opacity: 0.9;
                    font-weight: 300;
                }}

                .btn-hero {{
                    background: linear-gradient(45deg, #ffffff, #f8f9fa);
                    border: none;
                    padding: 15px 35px;
                    font-size: 1.1rem;
                    border-radius: 30px;
                    transition: all 0.3s ease;
                    box-shadow: 0 6px 25px rgba(255,255,255,0.3);
                    font-weight: 600;
                    letter-spacing: 1px;
                    text-transform: uppercase;
                    color: #000000 !important;
                }}

                .btn-hero:hover {{
                    transform: translateY(-3px) scale(1.05);
                    box-shadow: 0 10px 35px rgba(255,255,255,0.4);
                    background: linear-gradient(45deg, #f8f9fa, #ffffff);
                    color: #000000 !important;
                }}

                /* Навигация */
                .navbar {{
                    position: fixed;
                    top: 0;
                    width: 100%;
                    z-index: 1000;
                    background: transparent !important;
                    padding: 25px 0;
                    transition: background 0.3s ease;
                }}

                .navbar.scrolled {{
                    background: rgba(0,0,0,0.9) !important;
                    backdrop-filter: blur(15px);
                    padding: 15px 0;
                }}

                .navbar-brand {{
                    font-size: 1.8rem;
                    font-weight: 800;
                    color: white !important;
                    text-shadow: 2px 2px 8px rgba(0,0,0,0.8);
                }}

                .nav-link {{
                    font-weight: 600;
                    margin: 0 15px;
                    color: rgba(255,255,255,0.9) !important;
                    text-shadow: 1px 1px 4px rgba(0,0,0,0.7);
                    transition: all 0.3s ease;
                    font-size: 1.1rem;
                }}

                .nav-link:hover {{
                    color: #007bff !important;
                    transform: translateY(-2px);
                }}

                /* Статистика */
                .stats-section {{
                    position: absolute;
                    bottom: 50px;
                    left: 0;
                    right: 0;
                    z-index: 5;
                }}

                .stat-card {{
                    background: rgba(0, 0, 0, 0.7);
                    border-radius: 15px;
                    padding: 15px;
                    margin: 8px;
                    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
                    transition: all 0.3s ease;
                    backdrop-filter: blur(15px);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    height: 120px;
                    display: flex;
                    flex-direction: column;
                    justify-content: center;
                    align-items: center;
                }}

                .stat-card:hover {{
                    transform: translateY(-5px);
                    background: rgba(0, 0, 0, 0.8);
                    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.6);
                    border-color: rgba(255, 255, 255, 0.2);
                }}

                .stat-icon {{
                    font-size: 1.8rem;
                    margin-bottom: 8px;
                    color: #ffffff;
                    text-shadow: 0 2px 4px rgba(0,0,0,0.5);
                }}

                .stat-number {{
                    font-size: 1.6rem;
                    font-weight: bold;
                    color: #ffffff;
                    margin-bottom: 3px;
                    text-shadow: 0 2px 4px rgba(0,0,0,0.5);
                }}

                .stat-card p {{
                    font-size: 0.85rem;
                    font-weight: 600;
                    color: #e0e0e0;
                    margin: 0;
                    text-transform: uppercase;
                    letter-spacing: 0.8px;
                    text-shadow: 0 1px 2px rgba(0,0,0,0.5);
                }}

                /* Анимации */
                @keyframes fadeInUp {{
                    from {{
                        opacity: 0;
                        transform: translateY(50px);
                    }}
                    to {{
                        opacity: 1;
                        transform: translateY(0);
                    }}
                }}

                .main-content > * {{
                    animation: fadeInUp 1.5s ease-out;
                }}

                .hero-title {{
                    animation-delay: 0.3s;
                    animation-fill-mode: both;
                }}

                .hero-subtitle {{
                    animation-delay: 0.6s;
                    animation-fill-mode: both;
                }}

                .btn-hero {{
                    animation-delay: 0.9s;
                    animation-fill-mode: both;
                }}

                .stat-card {{
                    animation: fadeInUp 1s ease-out 1.2s both;
                }}

                .stat-card:nth-child(2) {{
                    animation-delay: 1.3s;
                }}

                .stat-card:nth-child(3) {{
                    animation-delay: 1.4s;
                }}

                .stat-card:nth-child(4) {{
                    animation-delay: 1.5s;
                }}

                /* Адаптивность */
                @media (max-width: 768px) {{
                    .hero-title {{
                        font-size: 3rem;
                    }}
                    .hero-subtitle {{
                        font-size: 1.2rem;
                        padding: 0 20px;
                    }}
                    .btn-hero {{
                        padding: 12px 30px;
                        font-size: 1rem;
                    }}
                    .navbar-brand {{
                        font-size: 1.4rem;
                    }}
                    .nav-link {{
                        font-size: 1rem;
                        margin: 0 8px;
                    }}
                }}

                @media (max-width: 576px) {{
                    .hero-title {{
                        font-size: 2.2rem;
                    }}
                    .hero-subtitle {{
                        font-size: 1rem;
                    }}
                    .btn-hero {{
                        padding: 10px 25px;
                        font-size: 0.9rem;
                    }}
                    .stats-section {{
                        bottom: 30px;
                    }}
                }}
            </style>
        </head>
        <body>
            <!-- Навигация -->
            <nav class="navbar navbar-expand-lg navbar-dark">
                <div class="container">
                    <a class="navbar-brand" href="/">
                        <i class="fas fa-car me-2"></i>
                        AUTOELITE
                    </a>
                    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                        <span class="navbar-toggler-icon"></span>
                    </button>
                    <div class="collapse navbar-collapse" id="navbarNav">
                        <ul class="navbar-nav ms-auto">
                            <li class="nav-item">
                                <a class="nav-link active" href="/">Главная</a>
                            </li>
                            <li class="nav-item">
                                <a class="nav-link" href="/cars/">Автомобили</a>
                            </li>
                            <li class="nav-item">
                                <a class="nav-link" href="/brands/">Бренды</a>
                            </li>
                            <li class="nav-item">
                                <a class="nav-link" href="/api/cars/">API</a>
                            </li>
                        </ul>
                    </div>
                </div>
            </nav>

            <!-- Главная секция с фоном на весь экран -->
            <section class="hero-section">
                <!-- Основной контент по центру -->
                <div class="main-content">
                    <h1 class="hero-title">AUTO ELITE</h1>
                    <a href="/cars/" class="btn btn-hero">
                        ОТКРЫТЬ КАТАЛОГ
                    </a>
                </div>

                <!-- Статистика внизу -->
                <div class="stats-section">
                    <div class="container">
                        <div class="row justify-content-center">
                            <div class="col-xl-2 col-md-3 col-6">
                                <div class="stat-card text-center">
                                    <div class="stat-icon">
                                        <i class="fas fa-car"></i>
                                    </div>
                                    <div class="stat-number">{car_count}+</div>
                                    <p>Автомобилей</p>
                                </div>
                            </div>
                            <div class="col-xl-2 col-md-3 col-6">
                                <div class="stat-card text-center">
                                    <div class="stat-icon">
                                        <i class="fas fa-flag"></i>
                                    </div>
                                    <div class="stat-number">{brand_count}+</div>
                                    <p>Брендов</p>
                                </div>
                            </div>
                            <div class="col-xl-2 col-md-3 col-6">
                                <div class="stat-card text-center">
                                    <div class="stat-icon">
                                        <i class="fas fa-award"></i>
                                    </div>
                                    <div class="stat-number">100%</div>
                                    <p>Качество</p>
                                </div>
                            </div>
                            <div class="col-xl-2 col-md-3 col-6">
                                <div class="stat-card text-center">
                                    <div class="stat-icon">
                                        <i class="fas fa-users"></i>
                                    </div>
                                    <div class="stat-number">500+</div>
                                    <p>Клиентов</p>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
            <script>
                // Эффект скролла для навигации
                window.addEventListener('scroll', function() {{
                    const navbar = document.querySelector('.navbar');
                    if (window.scrollY > 50) {{
                        navbar.classList.add('scrolled');
                    }} else {{
                        navbar.classList.remove('scrolled');
                    }}
                }});
            </script>
        </body>
        </ht    ml>
        """)


class CarListView(View):
    def get(self, request, *args, **kwargs):
        cars = Car.objects.all()

        # Фильтрация
        brand_id = request.GET.get('brand')
        if brand_id:
            cars = cars.filter(model__brand_id=brand_id)

        cars_html = ""
        for car in cars:
            # Определяем цвет статуса
            status_color = "success" if car.is_available else "danger"
            status_text = "В наличии" if car.is_available else "Продано"

            # Определяем цвет условия
            condition_color = "success" if car.condition == "NEW" else "warning" if car.condition == "DEMO" else "secondary"
            condition_text = "Новый" if car.condition == "NEW" else "С пробегом" if car.condition == "DEMO" else "Б/У"

            cars_html += f"""
            <div class="col-xl-4 col-md-6 mb-4">
                <div class="car-card card h-100 border-0">
                    <div class="card-img-container position-relative">
                        <img src="https://images.unsplash.com/photo-1542362567-b07e54358753?ixlib=rb-4.0.3&auto=format&fit=crop&w=600&q=80" 
                             class="card-img-top car-image" alt="{car.model.brand.name} {car.model.name}">
                        <div class="card-overlay"></div>
                        <div class="position-absolute top-0 end-0 m-3">
                            <span class="badge bg-{status_color} fs-6 px-3 py-2">{status_text}</span>
                        </div>
                        <div class="position-absolute top-0 start-0 m-3">
                            <span class="badge bg-{condition_color} fs-6 px-3 py-2">{condition_text}</span>
                        </div>
                    </div>

                    <div class="card-body">
                        <div class="d-flex justify-content-between align-items-start mb-3">
                            <h5 class="card-title mb-0">
                                <span class="brand-name">{car.model.brand.name}</span>
                                <span class="model-name">{car.model.name}</span>
                            </h5>
                            <span class="car-year badge bg-primary fs-6">{car.year}</span>
                        </div>

                        <h4 class="car-price mb-3">{car.price} ₽</h4>

                        <div class="car-specs mb-3">
                            <div class="row g-2">
                                <div class="col-6">
                                    <div class="spec-item">
                                        <i class="fas fa-tachometer-alt me-2"></i>
                                        <span>{car.mileage} км</span>
                                    </div>
                                </div>
                                <div class="col-6">
                                    <div class="spec-item">
                                        <i class="fas fa-paint-brush me-2"></i>
                                        <span>{car.color}</span>
                                    </div>
                                </div>
                                <div class="col-6">
                                    <div class="spec-item">
                                        <i class="fas fa-gas-pump me-2"></i>
                                        <span>{car.model.get_fuel_type_display()}</span>
                                    </div>
                                </div>
                                <div class="col-6">
                                    <div class="spec-item">
                                        <i class="fas fa-cog me-2"></i>
                                        <span>{car.model.get_transmission_display()}</span>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <p class="card-text car-description">{car.description[:120]}...</p>
                    </div>

                    <div class="card-footer bg-transparent border-0 pt-0">
                        <div class="d-grid gap-2">
                            <button class="btn btn-primary btn-lg">
                                <i class="fas fa-eye me-2"></i>Подробнее
                            </button>
                            <button class="btn btn-outline-light">
                                <i class="fas fa-calendar me-2"></i>Тест-драйв
                            </button>
                        </div>
                    </div>
                </div>
            </div>
            """

        brands = Brand.objects.all()
        brands_options = "".join([f'<option value="{brand.id}">{brand.name}</option>' for brand in brands])

        return HttpResponse(f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Каталог автомобилей - AutoElite</title>
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
            <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
            <style>
                :root {{
                    --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    --dark-bg: #0f172a;
                    --card-bg: rgba(30, 41, 59, 0.8);
                    --text-light: #f8fafc;
                    --text-muted: #94a3b8;
                    --accent: #818cf8;
                }}

                body {{
                    background: var(--dark-bg);
                    min-height: 100vh;
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    color: var(--text-light);
                }}

                .navbar {{
                    background: rgba(15, 23, 42, 0.95) !important;
                    backdrop-filter: blur(10px);
                    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
                }}

                .catalog-header {{
                    background: var(--primary-gradient);
                    padding: 4rem 0;
                    margin-bottom: 3rem;
                    position: relative;
                    overflow: hidden;
                }}

                .catalog-header::before {{
                    content: '';
                    position: absolute;
                    top: 0;
                    left: 0;
                    right: 0;
                    bottom: 0;
                    background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="50" cy="50" r="1" fill="rgba(255,255,255,0.1)"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>');
                    opacity: 0.3;
                }}

                .stats-bar {{
                    background: var(--card-bg);
                    backdrop-filter: blur(10px);
                    padding: 2rem;
                    border-radius: 20px;
                    margin-bottom: 2rem;
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    box-shadow: 0 20px 40px rgba(0,0,0,0.2);
                }}

                .stat-item {{
                    text-align: center;
                    padding: 1.5rem;
                    position: relative;
                }}

                .stat-item::after {{
                    content: '';
                    position: absolute;
                    right: 0;
                    top: 50%;
                    transform: translateY(-50%);
                    height: 60%;
                    width: 1px;
                    background: linear-gradient(to bottom, transparent, rgba(255,255,255,0.2), transparent);
                }}

                .stat-item:last-child::after {{
                    display: none;
                }}

                .stat-number {{
                    font-size: 2.5rem;
                    font-weight: bold;
                    background: var(--primary-gradient);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    margin-bottom: 0.5rem;
                }}

                .stat-label {{
                    color: var(--text-muted);
                    font-size: 0.9rem;
                    text-transform: uppercase;
                    letter-spacing: 2px;
                }}

                .filter-section {{
                    background: var(--card-bg);
                    backdrop-filter: blur(10px);
                    border-radius: 20px;
                    padding: 2.5rem;
                    margin-bottom: 3rem;
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    box-shadow: 0 20px 40px rgba(0,0,0,0.2);
                }}

                .form-control, .form-select {{
                    background: rgba(15, 23, 42, 0.6);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    color: var(--text-light);
                    border-radius: 15px;
                    padding: 1rem 1.5rem;
                    transition: all 0.3s ease;
                }}

                .form-control:focus, .form-select:focus {{
                    background: rgba(15, 23, 42, 0.8);
                    border-color: var(--accent);
                    box-shadow: 0 0 0 0.2rem rgba(129, 140, 248, 0.25);
                    color: var(--text-light);
                }}

                .form-control::placeholder {{
                    color: var(--text-muted);
                }}

                .btn-filter {{
                    background: var(--primary-gradient);
                    border: none;
                    color: white;
                    padding: 1rem 2rem;
                    border-radius: 15px;
                    font-weight: 600;
                    transition: all 0.3s ease;
                    width: 100%;
                }}

                .btn-filter:hover {{
                    transform: translateY(-2px);
                    box-shadow: 0 10px 25px rgba(102, 126, 234, 0.4);
                }}

                .car-card {{
                    background: var(--card-bg);
                    border: 1px solid rgba(255, 255, 255, 0.1);
                    border-radius: 20px;
                    overflow: hidden;
                    transition: all 0.3s ease;
                    height: 100%;
                    backdrop-filter: blur(10px);
                }}

                .car-card:hover {{
                    transform: translateY(-10px) scale(1.02);
                    box-shadow: 0 25px 50px rgba(0,0,0,0.3);
                    border-color: rgba(255, 255, 255, 0.2);
                }}

                .card-img-container {{
                    height: 250px;
                    overflow: hidden;
                    position: relative;
                }}

                .car-image {{
                    height: 100%;
                    width: 100%;
                    object-fit: cover;
                    transition: transform 0.3s ease;
                }}

                .car-card:hover .car-image {{
                    transform: scale(1.1);
                }}

                .card-overlay {{
                    position: absolute;
                    top: 0;
                    left: 0;
                    right: 0;
                    bottom: 0;
                    background: linear-gradient(to bottom, transparent 40%, rgba(0,0,0,0.8));
                    opacity: 0;
                    transition: opacity 0.3s ease;
                }}

                .car-card:hover .card-overlay {{
                    opacity: 1;
                }}

                .card-body {{
                    padding: 2rem;
                }}

                .brand-name {{
                    font-weight: 700;
                    color: var(--text-light);
                    font-size: 1.4rem;
                }}

                .model-name {{
                    font-weight: 400;
                    color: var(--accent);
                    font-size: 1.2rem;
                }}

                .car-year {{
                    background: var(--primary-gradient);
                    color: white !important;
                    padding: 0.5rem 1rem;
                    border-radius: 10px;
                    font-size: 0.9rem;
                }}

                .car-price {{
                    font-size: 1.8rem;
                    font-weight: bold;
                    background: var(--primary-gradient);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    margin: 1rem 0;
                }}

                .car-specs .spec-item {{
                    background: rgba(15, 23, 42, 0.6);
                    padding: 0.8rem 1rem;
                    border-radius: 12px;
                    font-size: 0.9rem;
                    color: var(--text-light);
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    transition: all 0.3s ease;
                }}

                .car-specs .spec-item:hover {{
                    background: rgba(15, 23, 42, 0.8);
                    transform: translateY(-2px);
                }}

                .car-specs i {{
                    color: var(--accent);
                    width: 20px;
                }}

                .car-description {{
                    color: var(--text-muted);
                    line-height: 1.6;
                    font-size: 0.95rem;
                }}

                .card-footer {{
                    background: transparent;
                    border-top: 1px solid rgba(255, 255, 255, 0.1);
                    padding: 1.5rem 2rem;
                }}

                .btn-primary {{
                    background: var(--primary-gradient);
                    border: none;
                    padding: 1rem 2rem;
                    border-radius: 15px;
                    font-weight: 600;
                    transition: all 0.3s ease;
                }}

                .btn-primary:hover {{
                    transform: translateY(-2px);
                    box-shadow: 0 10px 25px rgba(102, 126, 234, 0.4);
                }}

                .btn-outline-light {{
                    border: 2px solid var(--accent);
                    color: var(--accent);
                    background: transparent;
                    padding: 1rem 2rem;
                    border-radius: 15px;
                    font-weight: 600;
                    transition: all 0.3s ease;
                }}

                .btn-outline-light:hover {{
                    background: var(--accent);
                    color: white;
                    transform: translateY(-2px);
                }}

                .badge {{
                    font-weight: 600;
                    padding: 0.7rem 1.2rem;
                    border-radius: 12px;
                    font-size: 0.85rem;
                }}

                @media (max-width: 768px) {{
                    .catalog-header {{
                        padding: 3rem 0;
                    }}

                    .stat-item::after {{
                        display: none;
                    }}

                    .filter-section {{
                        padding: 1.5rem;
                    }}

                    .card-img-container {{
                        height: 200px;
                    }}

                    .card-body {{
                        padding: 1.5rem;
                    }}
                }}
            </style>
        </head>
        <body>
            <!-- Навигация -->
            <nav class="navbar navbar-expand-lg navbar-dark">
                <div class="container">
                    <a class="navbar-brand fw-bold fs-3" href="/">
                        <i class="fas fa-car me-2"></i>
                        AUTOELITE
                    </a>
                    <div class="navbar-nav ms-auto">
                        <a class="nav-link" href="/">Главная</a>
                        <a class="nav-link active" href="/cars/">Автомобили</a>
                        <a class="nav-link" href="/brands/">Бренды</a>
                        <a class="nav-link" href="/api/cars/">API</a>
                    </div>
                </div>
            </nav>

            <!-- Шапка каталога -->
            <div class="catalog-header">
                <div class="container position-relative">
                    <div class="row align-items-center">
                        <div class="col-lg-8">
                            <h1 class="display-3 fw-bold text-white mb-3">КАТАЛОГ АВТОМОБИЛЕЙ</h1>
                            <p class="lead text-white-50 mb-4">Найдите свой идеальный автомобиль среди наших премиальных предложений</p>
                        </div>
                        <div class="col-lg-4 text-lg-end">
                            <span class="badge bg-dark fs-5 px-4 py-2">{cars.count()} АВТОМОБИЛЕЙ</span>
                        </div>
                    </div>
                </div>
            </div>

            <div class="container">
                <!-- Статистика -->
                <div class="stats-bar">
                    <div class="row">
                        <div class="col-md-3 col-6">
                            <div class="stat-item">
                                <div class="stat-number">{cars.count()}</div>
                                <div class="stat-label">Всего авто</div>
                            </div>
                        </div>
                        <div class="col-md-3 col-6">
                            <div class="stat-item">
                                <div class="stat-number">{cars.filter(is_available=True).count()}</div>
                                <div class="stat-label">В наличии</div>
                            </div>
                        </div>
                        <div class="col-md-3 col-6">
                            <div class="stat-item">
                                <div class="stat-number">{cars.filter(condition='NEW').count()}</div>
                                <div class="stat-label">Новых</div>
                            </div>
                        </div>
                        <div class="col-md-3 col-6">
                            <div class="stat-item">
                                <div class="stat-number">{Brand.objects.count()}</div>
                                <div class="stat-label">Бренда</div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Фильтры -->
                <div class="filter-section">
                    <div class="row align-items-center">
                        <div class="col-md-4 mb-3">
                            <select class="form-select form-select-lg" onchange="location.href=this.value ? '/cars/?brand='+this.value : '/cars/'">
                                <option value="">Все бренды</option>
                                {brands_options}
                            </select>
                        </div>
                        <div class="col-md-4 mb-3">
                            <input type="text" class="form-control form-control-lg" placeholder="Поиск по названию...">
                        </div>
                        <div class="col-md-4 mb-3">
                            <button class="btn btn-filter w-100">
                                <i class="fas fa-filter me-2"></i>Применить фильтры
                            </button>
                        </div>
                    </div>
                </div>

                <!-- Список автомобилей -->
                <div class="row">
                    {cars_html or '''
                    <div class="col-12">
                        <div class="text-center py-5">
                            <i class="fas fa-car fa-3x text-muted mb-3"></i>
                            <h3 class="text-muted">Автомобили не найдены</h3>
                            <p class="text-muted">Попробуйте изменить параметры фильтрации</p>
                        </div>
                    </div>
                    '''}
                </div>
            </div>

            <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
        </body>
        </html>
        """)


class BrandListView(View):
    def get(self, request, *args, **kwargs):
        brands = Brand.objects.all()
        brands_html = ""

        for brand in brands:
            brands_html += f"""
            <div class="col-md-4 mb-4">
                <div class="card text-center h-100">
                    <div class="card-body">
                        <h4 class="card-title">{brand.name}</h4>
                        <p class="text-muted">{brand.country}</p>
                        <p class="card-text">{brand.description[:100]}...</p>
                        <p class="text-muted">Основан в {brand.founded_year} году</p>
                        <p class="text-primary">
                            <strong>{brand.models.count()} моделей</strong>
                        </p>
                        <a href="/cars/?brand={brand.id}" class="btn btn-primary">
                            Смотреть автомобили
                        </a>
                    </div>
                </div>
            </div>
            """

        return HttpResponse(f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Бренды - AutoElite</title>
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
        </head>
        <body>
            <nav class="navbar navbar-dark bg-dark">
                <div class="container">
                    <a class="navbar-brand" href="/">🏎️ AutoElite</a>
                    <a class="nav-link text-light" href="/">Главная</a>
                </div>
            </nav>

            <div class="container mt-4">
                <h1 class="text-center mb-4">Наши бренды</h1>
                <div class="row">
                    {brands_html or '<div class="col-12"><div class="alert alert-info">Бренды не найдены</div></div>'}
                </div>
            </div>
        </body>
        </html>
        """)


# Остальные API ViewSets оставляем без изменений
# ... после BrandListView добавьте все остальные ViewSets:

class BrandViewSet(viewsets.ModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer


class CarModelViewSet(viewsets.ModelViewSet):
    queryset = CarModel.objects.all()
    serializer_class = CarModelSerializer

    def get_queryset(self):
        queryset = CarModel.objects.all()
        brand_id = self.request.query_params.get('brand_id')
        if brand_id:
            queryset = queryset.filter(brand_id=brand_id)
        return queryset


class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer

    def get_queryset(self):
        queryset = Car.objects.all()

        # Фильтрация по бренду
        brand_id = self.request.query_params.get('brand_id')
        if brand_id:
            queryset = queryset.filter(model__brand_id=brand_id)

        # Фильтрация по модели
        model_id = self.request.query_params.get('model_id')
        if model_id:
            queryset = queryset.filter(model_id=model_id)

        # Фильтрация по году
        min_year = self.request.query_params.get('min_year')
        max_year = self.request.query_params.get('max_year')
        if min_year:
            queryset = queryset.filter(year__gte=min_year)
        if max_year:
            queryset = queryset.filter(year__lte=max_year)

        # Фильтрация по цене
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        # Фильтрация по доступности
        available_only = self.request.query_params.get('available_only')
        if available_only and available_only.lower() == 'true':
            queryset = queryset.filter(is_available=True)

        return queryset

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['model__brand', 'year', 'condition', 'is_available']
    search_fields = ['model__name', 'model__brand__name', 'color', 'vin']
    ordering_fields = ['price', 'year', 'mileage', 'created_at']
    ordering = ['-created_at']

    @action(detail=True, methods=['post'])
    def mark_sold(self, request, pk=None):
        car = self.get_object()
        car.is_available = False
        car.save()
        return Response({'status': 'car marked as sold'})

    @action(detail=False)
    def available_cars(self, request):
        available_cars = Car.objects.filter(is_available=True)
        serializer = self.get_serializer(available_cars, many=True)
        return Response(serializer.data)


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer


class TestDriveViewSet(viewsets.ModelViewSet):
    queryset = TestDrive.objects.all()
    serializer_class = TestDriveSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    @action(detail=True, methods=['post'])
    def mark_delivered(self, request, pk=None):
        order = self.get_object()
        order.status = 'DELIVERED'
        order.save()
        return Response({'status': 'order delivered'})