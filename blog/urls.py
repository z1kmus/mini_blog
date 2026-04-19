from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = 'home'),
    path('posts/', views.all_posts, name='posts'),
    path('posts/<int:pk>/', views.post, name='post'),
]