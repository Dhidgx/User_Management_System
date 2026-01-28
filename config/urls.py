from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from users import views as user_views  # Your nickname has an underscore _

urlpatterns = [
    path('admin/', admin.site.urls), 
    
    # FIXED: Changed 'user.views' to 'user_views'
    path('register/', user_views.register, name='register'), 
    
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='users/logout.html'), name='logout'),
]