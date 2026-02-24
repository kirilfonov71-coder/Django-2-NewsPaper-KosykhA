from django.urls import path
from .views import NewsList, NewsDetail

urlpatterns = [
    path('news/', NewsList.as_view(), name='news_list'),
    path('news/<int:news_id>/', NewsDetail.as_view(), name='news_detail'),
]