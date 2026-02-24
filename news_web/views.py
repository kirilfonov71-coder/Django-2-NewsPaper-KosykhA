from django.views.generic import ListView, DetailView
from .models import Post

class NewsList(ListView): # список всех новостей с датой создания в порядке убывания
    model = Post
    template_name = 'new_list.html'
    context_object_name = 'news'

    def get_queryset(self):
        return Post.objects.filter(post_type='NEW').order_by('-when_created')


class NewsDetail(DetailView): # полная информация об одной новости
    model = Post
    template_name = 'default.html'
    context_object_name = 'news_items'
    pk_url_kwarg = 'news_id'

    def get_queryset(self):
        return Post.objects.filter(post_type='NEW')
