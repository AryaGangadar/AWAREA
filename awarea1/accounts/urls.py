from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),

    # Login Routes
    path('login/citizen/', views.login_citizen, name='user_login'),
    path('login/admin/', views.login_admin, name='admin_login'),
    path('login/authority/', views.login_authority, name='authority_login'),

    # Logout
    path('logout/', views.logout_view, name='logout'),

    # Profile
    path('profile/', views.profile_view, name='profile'),
]
