from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('desayunos/', views.desayunos, name='desayunos'),
    path('almuerzos/', views.almuerzos, name='almuerzos'),
    path('cenas/', views.cenas, name='cenas'),
    path('plato-del-dia/', views.plato_del_dia, name='plato_del_dia'),

]
