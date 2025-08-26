from django.shortcuts import render
from .models import MiniPosts
from django.views.generic.list import ListView

class MiniPostsListView(ListView):
    model = MiniPosts
    paginate_by = 4
    template_name = 'articles/mini_articles_list.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category_title = self.kwargs.get('cat')
        context['category'] = category_title
        return context
    
    def get_queryset(self):
        query = super(MiniPostsListView, self).get_queryset()
        category_title = self.kwargs.get('cat')
        if category_title:
            query = query.filter(category__title__iexact=category_title)
        return query