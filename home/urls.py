from django.urls import path
from home import views


urlpatterns = [
    path('', views.index , name='home'),
    path('category/<int:category_id>/', views.index, name='category_news'),
   
    path('news-details/<slug:slug>/', views.news_detail, name='singlenews'),
    # path(r'^news-details/(?P<slug>[-\w]+)/$', views.news_detail, name='singlenews'),
    # path('breaking-news/', views.breaking_news, name='breaking_news'), 
]