from django.urls import path
from . import views
urlpatterns = [
    path('getadduserpage/', views.GetAddUserpage, name='getadduserpage'),
]