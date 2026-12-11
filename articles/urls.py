from django.urls import path
from . import views, api

urlpatterns = [
    path('articles', views.article_list, name='article_list'),
    path('articles/create', views.article_create, name='article_create'),
    path('articles/<int:id>/edit', views.article_edit, name='article_edit'),

    path('api/articles', api.articles_api, name='articles_api'),
    path('api/articles/<int:id>', api.article_api, name='article_api'),
]