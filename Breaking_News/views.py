from django.shortcuts import render
# from news_categories.models import Category
from news_section.models import News
# Create your views here.
def breaking_news(request):
    breaking_news_list = News.objects.filter(is_breaking=True).order_by('-published_date')
    context = {
        'breaking_news_list': breaking_news_list,
    }
    return render(request,'breaking_news.html',context)