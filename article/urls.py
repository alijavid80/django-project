from django.urls import path

from . import views

urlpatterns = [
    path('', views.article_list, name='articles'),
    path('article/<str:subject>', views.article_detail, name='article'),
    path('create/', views.article_create, name='article_create'),
    path('update/<str:subject>', views.article_update, name='article_update'),
    path('delete/<str:subject>', views.article_delete, name='article_delete'),
]