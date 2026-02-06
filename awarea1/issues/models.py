from django.db import models
from django.contrib.auth.models import User
from django.conf import settings


# =========================
# AUTHORITY
# =========================
class Authority(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="authority")
    name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)

    profile_image = models.ImageField(
        upload_to='authority_profiles/',
        null=True,
        blank=True
    )
    def __str__(self):
        return self.name


# =========================
# ISSUE
# =========================
class Issue(models.Model):

    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("InProgress", "In Progress"),
        ("Resolved", "Resolved"),
        ("Rejected", "Rejected"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reported_issues")

    authority = models.ForeignKey(
        Authority,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_issues"
    )

    report_id = models.CharField(max_length=50, unique=True)

    description = models.TextField()
    location = models.CharField(max_length=255)
    image = models.ImageField(upload_to="issues/", null=True, blank=True)

    # AI DATA
    mood = models.CharField(max_length=50, blank=True, null=True)
    title = models.CharField(max_length=255, blank=True, null=True)
    ai_department = models.CharField(max_length=100, blank=True, null=True)
    ai_priority = models.CharField(max_length=50, blank=True, null=True)
    ai_formal_complaint = models.TextField(blank=True, null=True)
    ai_action_plan = models.TextField(blank=True, null=True)
    explanation = models.TextField(blank=True, null=True)

    # STATUS
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    authority_remark = models.TextField(blank=True, null=True)
    admin_remark = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Issue #{self.report_id}"


# =========================
# FEEDBACK
# =========================
class Feedback(models.Model):

    CATEGORY_CHOICES = [
        ("feedback", "Feedback"),
        ("complaint", "Complaint"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="feedbacks")

    subject = models.CharField(max_length=200)
    message = models.TextField()

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    status = models.CharField(
        max_length=20,
        default="new"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    is_reviewed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.category.upper()} - {self.subject}"
