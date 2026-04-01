from django.urls import path
from . import views

urlpatterns = [
    # Chat yo'llari
    path('', views.index, name='index'),

    
    # Auth yo'llari
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),


    path('delete/<int:msg_id>/', views.delete_message, name='delete_message'),
    path('edit/<int:msg_id>/', views.edit_message, name='edit_message'),
]