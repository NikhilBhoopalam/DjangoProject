from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('success/', views.success, name='success'),

    # CRUD API endpoints (JSON)
    path('api/users/', views.api_users_list, name='api_users_list'),
    path('api/users/<str:email>/', views.api_user_by_email, name='api_user_by_email'),
    path('api/users/<str:email>/update/', views.api_user_update, name='api_user_update'),
    path('api/users/<str:email>/delete/', views.api_user_delete, name='api_user_delete'),
]
