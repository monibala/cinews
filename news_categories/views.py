from django.shortcuts import render
from .models import Category
from news_section.models import News
from django.shortcuts import render, get_object_or_404
# Create your views here.
def news_category(request,cat=None):
    res= {}
    res['news_category']=Category.objects.all()
    res['newslist'] = News.objects.all().order_by('-id')
    res['title'] = "Our News"
    if cat is not None:
        category = get_object_or_404(Category, slug=cat)
        res['newslist'] = res['newslist'].filter(category__slug=cat)
        # res['title'] = Category.objects.get(slug=cat).name
        res['titles'] = category.name
    return render(request,'news-categories.html',res)