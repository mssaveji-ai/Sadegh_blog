from posts.models import MiniPosts
from articles.models import category

def mini_posts_processor(request):
    return {
        'global_mini_posts': MiniPosts.objects.all().order_by('-created_date')[:3],
        'categories': category.objects.all(),
    }