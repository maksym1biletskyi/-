from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    # Статті
    path('', views.article_list, name='article_list'),
    path('articles/create/', views.article_create, name='article_create'),
    path('articles/<int:pk>/', views.article_detail, name='article_detail'),
    path('articles/<int:pk>/edit/', views.article_update, name='article_update'),
    path('articles/<int:pk>/delete/', views.article_delete, name='article_delete'),

    # Статті користувача
    path('my/', views.my_articles, name='my_articles'),
    path('user/<str:username>/', views.user_articles, name='user_articles'),

    # Коментарі
    path('comments/<int:pk>/delete/', views.comment_delete, name='comment_delete'),
    path('user/<str:username>/comments/', views.user_comments, name='user_comments'),
]
