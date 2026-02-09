from django.urls import path
from .views import (
    new_password,
    signup_view,
    home_view,
    about_view,
    recent_view,
    login_view,
    logout_view,
)
from django.contrib.auth import views as auth_view


urlpatterns = [
    path("signup/", signup_view, name="signup"),
    path("", home_view, name="home"),
    path("about/", about_view, name="about"),
    path("recent/", recent_view, name="recent"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("changepassword/",new_password,name="change_password"),
]
