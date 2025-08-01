from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('', views.home, name='home'),
    path('reviews/', views.review_list, name='review_list'),
    path('reviews/add/', views.add_review, name='add_review'),
    path('reviews/<int:pk>/', views.review_detail, name='review_detail'),
]