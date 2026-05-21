from django.urls import path

from . import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('comments/', views.comment_list, name='comments'),
    path('comments/create/', views.comment_create, name='comment_create'),
]