from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponseForbidden
from django.core.paginator import Paginator
from django.contrib.auth import get_user_model

from issues.models import Issue, Authority, Feedback

User = get_user_model()


# =========================
# HELPERS
# =========================
def is_admin(user):
    return user.is_staff


def is_authority(user):
    return Authority.objects.filter(user=user).exists()


# =========================
# ADMIN DASHBOARD
# =========================
#========================
#@user_passes_test(is_admin, login_url="/accounts/login/admin/")
#def admin_dashboard(request):
   # issues = Issue.objects.all().order_by("-created_at")
  #  return render(request, "dashboard/admin_dashboard.html", {
  #      "issues": issues
  #  })
#

# =========================
# ADMIN OVERVIEW
# =========================
@user_passes_test(is_admin, login_url="/accounts/login/admin/")
def admin_overview(request):
    context = {
        "total_users": User.objects.count(),
        "total_issues": Issue.objects.count(),
        "pending_issues": Issue.objects.filter(status="Pending").count(),
        "recent_issues": Issue.objects.order_by("-created_at")[:5],
        "total_feedbacks": Feedback.objects.count(),
        "recent_feedbacks": Feedback.objects.order_by("-created_at")[:5],
    }
    return render(request, "dashboard/admin/overview.html", context)


# =========================
# ADMIN ALL ISSUES
# =========================
@user_passes_test(is_admin, login_url="/accounts/login/admin/")
def admin_all_issues(request):
    query = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()

    issues = Issue.objects.all().order_by("-created_at")

    if query:
        issues = issues.filter(
            report_id__icontains=query
        ) | issues.filter(
            location__icontains=query
        ) | issues.filter(
            user__username__icontains=query
        ) | issues.filter(
            description__icontains=query
        )

    if status:
        issues = issues.filter(status=status)

    paginator = Paginator(issues, 8)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "dashboard/admin_all_issues.html", {
        "page_obj": page_obj,
        "query": query,
        "selected_status": status
    })


# =========================
# AUTHORITY DASHBOARD
# =========================
@login_required
def authority_dashboard(request):

    if not is_authority(request.user):
        return HttpResponseForbidden("Not an authority")

    authority = Authority.objects.get(user=request.user)

    # IMPORTANT: Use authority FK instead of ai_department
    issues = Issue.objects.filter(authority=authority).order_by("-created_at")

    return render(request, "dashboard/authority_dashboard.html", {
        "issues": issues,
        "authority": authority
    })


# =========================
# AUTHORITY ISSUE DETAIL
# =========================
@login_required
def authority_issue_detail(request, issue_id):

    if not is_authority(request.user):
        return HttpResponseForbidden("Unauthorized")

    issue = get_object_or_404(Issue, id=issue_id)

    return render(request, "dashboard/authority_issue_detail.html", {
        "issue": issue
    })


# =========================
# AUTHORITY UPDATE STATUS
# =========================
@login_required
def authority_update_issue_status(request, issue_id):

    if not is_authority(request.user):
        return HttpResponseForbidden("Unauthorized")

    issue = get_object_or_404(Issue, id=issue_id)

    if request.method == "POST":
        action = request.POST.get("action")
        remark = request.POST.get("remark")

        if action == "progress":
            issue.status = "InProgress"
        elif action == "resolved":
            issue.status = "Resolved"
        elif action == "rejected":
            issue.status = "Rejected"

        issue.authority_remark = remark
        issue.save()

    return redirect("dashboard:authority_issue_detail", issue_id=issue.id)


# =========================
# ADMIN FEEDBACK / SUBMISSIONS
# =========================
@staff_member_required
def admin_submissions(request):
    submissions = Feedback.objects.all().order_by("-created_at")
    return render("dashboard/admin_submissions.html", {
        "submissions": submissions
    })


@login_required
@user_passes_test(is_admin)
def admin_feedbacks(request):
    feedbacks = Feedback.objects.select_related("user").order_by("-created_at")
    return render(request, "dashboard/admin_feedbacks.html", {
        "feedbacks": feedbacks
    })


@staff_member_required
def review_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id)
    feedback.is_reviewed = True
    feedback.status = "Reviewed"
    feedback.save()
    return redirect("dashboard:admin_feedbacks")
