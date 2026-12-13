from django.urls import path
from . import views
urlpatterns = [
   path("getAdditionpage/", views.Additionpage, name="Additionpage"),
   path("addition/", views.addition, name="addition")
]
