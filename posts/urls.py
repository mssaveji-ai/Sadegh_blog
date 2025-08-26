from django.urls import path
from . import views

urlpatterns = [
    path('mini-post-list/', views.MiniPostsListView.as_view(), name='mini_post_list'),
    path('mini-post-list/<cat>', views.MiniPostsListView.as_view(), name='mini_post_category_list')
]