from django.urls import path,include
from greeting import views
urlpatterns = [
  path('', views.greet),
  path('app1/',include('app1.urls')),
]