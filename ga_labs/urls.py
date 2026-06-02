from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/ruleta/', views.api_ruleta, name='api_ruleta'),
    path('api/torneo/', views.api_torneo, name='api_torneo'),
    path('api/crossover/', views.api_crossover, name='api_crossover'),
    path('api/mutacion/', views.api_mutacion, name='api_mutacion'),
    path('api/completo/', views.api_completo, name='api_completo'),
]
