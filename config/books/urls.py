from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('testing/', views.testing, name='testing'),
    path('available/', views.available, name='available'),
]