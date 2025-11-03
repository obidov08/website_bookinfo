from django.urls import path
from django.contrib.admin import register
from .views import dashboard, login_user, search, logout_user, register, book_detail, reset_password_view
from bookinfo.views import dashboard




urlpatterns = [
    path('', dashboard, name='home'),
    path('search/', search, name='search'),
    path('login/', login_user, name='login_user'),
    path('logout/', logout_user, name='logout_user'),
    path('register/', register, name='register'),
    path('book/<int:pk>/', book_detail, name='book_detail'),
    path("reset-password/", reset_password_view, name="reset_password"),
]
