from django.urls import path 
from django.contrib.auth import views as auth_views

from . import views

urlpatterns = [ 
    path("", views.home, name="home"),
    path("login/", auth_views.LoginView.as_view(template_name="uzytkownik/login.html"), name="login"),
    path("register/", views.register, name="register"),
    path("logout/", auth_views.LogoutView.as_view(),name="logout"),
    path("biznes/", views.biznes, name="biznes"),
    path("mbiznesy/", views.mbiznesy, name="moje_biznesy"),
    path("mrezerwacje/", views.mrezerwacje, name="moje_rezerwacje"),
    path("polubione/", views.polubione, name="polubione"),
    path("polub/<int:pk>/", views.polub, name="polub"),
    path("kategoria/<slug:slug>/", views.kategoria, name="kategoria_search"),
    path("firma/<int:pk>/", views.firmredirect, name="firma_redirect"),
    path("search/", views.search, name="search_results"),
]