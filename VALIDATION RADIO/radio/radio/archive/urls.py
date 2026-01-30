from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('users/', views.user_management, name='user_management'),
    path('users/add/', views.add_user, name='add_user'),
    path('users/edit/<int:user_id>/', views.edit_user, name='edit_user'),
    path('users/delete/<int:user_id>/', views.delete_user, name='delete_user'),
    path('categories/manage/', views.category_management, name='category_management'),
    path('categories/add/', views.add_category, name='add_category'),
    path('categories/edit/<int:category_id>/', views.edit_category, name='edit_category'),
    path('categories/delete/<int:category_id>/', views.delete_category, name='delete_category'),
    path('categories/', views.categories, name='categories'),
    path('categories/<int:category_id>/', views.category_detail, name='category_detail'),
    path('audio/', views.audio_management, name='audio_management'),
    path('audio/add/', views.add_audio, name='add_audio'),
    path('audio/edit/<int:audio_id>/', views.edit_audio, name='edit_audio'),
    path('audio/delete/<int:audio_id>/', views.delete_audio, name='delete_audio'),
    path('audio/delete-bulk/', views.delete_bulk_audio, name='delete_bulk_audio'),
    path('audio/normalize-bulk/', views.normalize_bulk_audio, name='normalize_bulk_audio'),
    path('audio/<int:audio_id>/', views.audio_detail, name='audio_detail'),
    path('audio/download/<int:audio_id>/', views.download_audio, name='download_audio'),
    path('logout/', views.logout_view, name='logout'),
]
