from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),       # Homepage
    path('about/', views.about_me, name='about_me'),  # About Me page
]
