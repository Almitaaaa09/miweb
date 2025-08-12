from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog_home, name='blog_home'),
    path('recomendaciones/', views.blog_recomendaciones, name='blog_recomendaciones'),
    path('autores/', views.blog_autores, name='blog_autores'),  # Opcional
]


