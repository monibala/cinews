from django.urls import path
from news_categories import views


urlpatterns = [
    path('category/', views.news_category, name='category-news'),
    path('category/<slug:cat>', views.news_category , name="catnews"),
]