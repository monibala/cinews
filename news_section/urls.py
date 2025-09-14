from django.urls import path
from news_section import views


urlpatterns = [
    path('news-update/', views.all_news, name='news-update'),
  
]