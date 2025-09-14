from django.shortcuts import render
from .models import News
# Create your views here.
def all_news(request):
    res = {}
    res['all_news']= News.objects.all()
    return render(request,'all-news.html',res)