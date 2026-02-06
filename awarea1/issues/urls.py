from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.homepage, name='homepage'),

    # Report
   # path('report/', views.report_gate, name='report_gate'),        # checks login
    path('report/', views.report_issue, name='report_issue'),  # actual POST handler

    # Track
    path('track/', views.track_issue, name='track_issue'),

    # Issue detail
    path('issue/<int:issue_id>/', views.issue_detail, name='issue_detail'),

    # Feedback
    path('feedback/submit/', views.submit_feedback, name='submit_feedback'),

    # Login required page
    path('login-required/', views.login_required_page, name='login_required'),
]
