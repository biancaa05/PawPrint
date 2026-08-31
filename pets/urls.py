from django.urls import path
from . import views

urlpatterns = [
    path('', views.pet_feed_view, name='feed'),
    path('feed/', views.pet_feed_view, name='feed'),
    path('register/', views.register_view, name='register'),
    path('add-pet/', views.add_pet_view, name='add_pet'),
    path('profil/', views.edit_profile_view, name='edit_profile'),
]