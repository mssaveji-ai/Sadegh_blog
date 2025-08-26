from django.urls import path
from . import views

urlpatterns = [
    path('',views.home , name = 'home-page'),
    path('article/<slug:slug>', views.article_detail , name ='article-detail'),
    path('articles-list/', views.articlesListView.as_view(), name='articles_list'),
    path('articles-list/<cat>', views.articlesListView.as_view(), name='articles_category_list')
]
