from django.urls import path
from .views import index, register_views, logout_view, login_view


urlpatterns = [
    path('', index, name = 'index'),
    path('register/', register_views, name='register'),
    path('logout/', logout_view, name ='logout'),
    path('login/', login_view, name='login')
]

