from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('add/', views.add_complaint),
    path('resolve/<int:id>/', views.mark_resolved),
]