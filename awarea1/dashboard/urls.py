from django.urls import path
from . import views

app_name = "dashboard"

urlpatterns = [

    # ======================
    # ADMIN ROUTES
    # ======================
    path("admin/", views.admin_overview, name="admin_overview"),
    path("admin/overview/", views.admin_overview, name="admin_overview"),
    path("admin/issues/", views.admin_all_issues, name="admin_all_issues"),
    path("admin/feedbacks/", views.admin_feedbacks, name="admin_feedbacks"),
    path("admin/feedbacks/review/<int:feedback_id>/", views.review_feedback, name="review_feedback"),
    path("admin/submissions/", views.admin_submissions, name="admin_submissions"),

    # ======================
    # AUTHORITY ROUTES
    # ======================
    path("authority/", views.authority_dashboard, name="authority_dashboard"),
    path("authority/issue/<int:issue_id>/", views.authority_issue_detail, name="authority_issue_detail"),
    path("authority/issue/<int:issue_id>/update/", views.authority_update_issue_status, name="authority_update_issue_status"),

]
