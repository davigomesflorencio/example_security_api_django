
from django.urls import path

from .views import LoginView, LogoutView, ProfileView, RegisterView

# Setup the URLs and include login URLs for the browsable API.
urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]