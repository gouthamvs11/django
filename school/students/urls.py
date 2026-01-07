from django.urls import path
from .views import classroom_view

urlpatterns = [
    path("", classroom_view, name="home"),      # home page
    path("classroom/", classroom_view, name="classroom"),
]
