from django.urls import path,include
from .views import *

urlpatterns = [
   path("", HomePage,name="home"),
   path("about/",AboutPage,name="about")
]
