from django.urls import path
from .views import HelloView,LoginView

urlpatterns = [
    path('hello/', HelloView.as_view()),
    path('login/', LoginView.as_view()),
]