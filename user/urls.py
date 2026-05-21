from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_page, name='user'),
    path('admin_panel/', views.admin_panel, name='admin_panel'),

    path('register/', views.user_register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    # update
    # delete
    path('comments_need_permission/',views.waiting_comments, name='waiting_comments'),
    path('check_comment/<int:id>/', views.check_comment, name='check_comment'),
    path('waiting_articles_for_updates/', views.waiting_articles_for_updates, name='waiting_articles_for_updates'),
    path('check_article_update/<str:subject>/', views.check_article_update, name='check_article_update'),
    path('waiting_articles_for_delete/', views.waiting_articles_for_delete, name='waiting_articles_for_delete'),
    path('check_article_delete/<str:subject>/', views.check_article_delete, name='check_article_delete'),
]
