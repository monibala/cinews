from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from news_categories.models import Category
from news_section.models import News
# Create your views here.
def index(request, category_id=None):
    # news_categories = Category.objects.all()
    # for category in news_categories:
    #     # Add the ordered queryset as an attribute to the category object
    #     category.ordered_news_set = category.news_set.order_by('-published_date')
        
    news_categories = Category.objects.filter(news__isnull=False).distinct()
    for category in news_categories:
        category.ordered_news_set = category.news_set.order_by('-published_date')
    
    
    breaking_news_list = News.objects.filter(is_breaking=True).order_by('-published_date')
    # if category_id:
    #     news_list = News.objects.filter(category_id=category_id)
    # else:
    news_list = News.objects.all().order_by('-id')
    without_breaking_newslist = News.objects.filter(is_breaking=False).order_by('-published_date')
    news_category=Category.objects.all()
    context = {
        'news_categories': news_categories,
        'news_category':news_category ,
        'breaking_news_list': breaking_news_list,
        'without_breaking_newslist': without_breaking_newslist ,
        'news_list': news_list,
    }
    return render(request, 'index.html', context)

def news_detail(request,slug=None):
    res = {}
    res['news_list']= News.objects.all().order_by('-id')
    res['news_category']=Category.objects.all()
    if slug is not None:
        #for single news
        res['single_news'] = News.objects.get(slug=slug)
    return render(request,'detail.html',res)

# def index(request,category_id):
#     category = get_object_or_404(Category, id=category_id)
#     news_list = News.objects.filter(category=category).order_by('-published_date')
#     breaking_news_list = News.objects.filter(is_breaking=True).order_by('-published_date')
#     context = {
#         'category': category,
#         'news_list': news_list,
#         'breaking_news_list': breaking_news_list,
#     }
#     return render(request,'index.html', context)


# def category_news(request, category_id):
#     category = get_object_or_404(Category, id=category_id)
#     news_list = News.objects.filter(category=category).order_by('-published_date')
#     context = {
#         'category': category,
#         'news_list': news_list,
#     }
#     return render(request, 'news/category_news.html', context)

# def breaking_news(request):
#     breaking_news_list = News.objects.filter(is_breaking=True).order_by('-published_date')
#     context = {
#         'breaking_news_list': breaking_news_list,
#     }
#     return render(request, 'news/breaking_news.html', context)
