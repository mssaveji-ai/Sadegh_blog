from multiprocessing import get_context
from django.shortcuts import get_object_or_404, render
from .models import articles, category
from django.views.generic.list import ListView

def home(request):
    posts = articles.objects.all().order_by('-created_date')
    return render(request,'editorial/index.html',{'posts':posts})

def article_detail(request,slug):
    post = get_object_or_404(articles, slug=slug)
    return render(request,'articles/article_detail.html', {'post':post})

class articlesListView(ListView):
    model = articles
    paginate_by = 2
    template_name = 'articles/articles_list.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category_title = self.kwargs.get('cat')
        context['category'] = category_title
        return context

    def get_queryset(self):
        query = super(articlesListView, self).get_queryset()
        category_title = self.kwargs.get('cat')
        if category_title:
            query = query.filter(category__title__iexact=category_title)
        return query
