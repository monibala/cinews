from django.urls import path
from Breaking_News import views


urlpatterns = [
    path('breaking-news/', views.breaking_news, name='breaking-news'),
  
]