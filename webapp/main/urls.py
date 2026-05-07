# Plik do zarządzania ścieżkami w aplikacji. Zawiera listę ścieżek powiązanych z widokami.

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about', views.about, name='about'),
    path('kraje', views.countries, name='countries'),
    path('kraje/<slug:country_slug>/atrakcje/<slug:attraction_slug>', views.attraction_detail, name='attraction_detail'),

    path('login', views.login_user, name='login_user'),
    path('register', views.register, name='register_user'),
    path('logout', views.logout_user, name='logout_user')
]
