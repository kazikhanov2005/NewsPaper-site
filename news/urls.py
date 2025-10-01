from django.urls import path
from .views import *

urlpatterns = [
    path('news/', NewList.as_view(), name='news_list'),
    path('news/<int:pk>', NewDetail.as_view(), name='news_detail'),
    path('news/create/', NewCreate.as_view(), name='news_create'),
    path('news/<int:pk>/delete/', NewDelete.as_view(), name='news_delete'),
    path('articles/', ArticleList.as_view(), name='articles_list'),
    path('articles/<int:pk>', ArticlesDetail.as_view(), name='articles_detail'),
    path('articles/create/', ArticlesCreate.as_view(), name='articles_create'),

]