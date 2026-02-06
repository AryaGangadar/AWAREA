from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.template.loader import render_to_string

from .forms import FeedbackForm
from .models import Issue, Authority
from .ai_engine import detect_mood
from .offline_ai import generate_issue_ai_data_offline


# =========================
# REPORT GATE (LOGIN CHECK)
# =========================
#def report_gate(request):
    #if not request.user.is_authenticated:
       ## return render(request, "auth/login_alert.html", {
          #  "next": "/en/report/"
       # })
  #  return redirect("report_issue")


# =========================
# HOMEPAGE
# =========================
def homepage(request):
    # Admins go to admin dashboard
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("dashboard:admin_overview")

    authorities = Authority.objects.filter(is_active=True)
    feedback_form = FeedbackForm()

    return render(request, "issues/home_page.html", {
        "authorities": authorities,
        "feedback_form": feedback_form
    })


# =========================
# REPORT ISSUE
# =========================

def report_issue(request):

    if not request.user.is_authenticated:
        return HttpResponse("LOGIN_REQUIRED", status=401)
    if request.method != "POST":
        return redirect("homepage")

    report_id = request.POST.get("report_id", "").strip()
    description = request.POST.get("issue", "").strip()
    location = request.POST.get("location", "").strip()
    image = request.FILES.get("img")
    authority_id = request.POST.get("authority")

    # Validation
    if not all([report_id, description, location, authority_id]):
        messages.error(request, "Please fill all required fields.")
        return redirect("homepage")

    if Issue.objects.filter(user=request.user, report_id=report_id).exists():
        messages.error(request, "Report ID already used.")
        return redirect("homepage")

    authority = get_object_or_404(Authority, id=authority_id, is_active=True)

    # AI Processing
    ai_data = generate_issue_ai_data_offline(description, location)
    mood = detect_mood(description)

    Issue.objects.create(
        user=request.user,
        authority=authority,
        report_id=report_id,
        description=description,
        location=location,
        image=image,
        mood=mood,
        title=ai_data.get("title"),
        ai_department=ai_data.get("department"),
        ai_priority=ai_data.get("priority"),
        ai_formal_complaint=ai_data.get("formal_complaint"),
        ai_action_plan=ai_data.get("action_plan"),
        explanation=f"This issue appears to be {mood.lower()} based on the reported text."
    )

    messages.success(request, "Report submitted successfully!")
    return redirect("homepage")


# =========================
# TRACK ISSUE (AJAX PARTIAL)
# =========================

def track_issue(request):

    if not request.user.is_authenticated:
        return HttpResponse(status=401)

    if request.method != "POST":
        return redirect("homepage")

    report_id = request.POST.get("report_id", "").strip()

    tracked_issues = Issue.objects.filter(
        user=request.user,
        report_id__iexact=report_id
    )

    html = render_to_string(
        "issues/partials/track_result.html",
        {"tracked_issues": tracked_issues},
        request=request
    )

    return HttpResponse(html)


# =========================
# ISSUE DETAIL
# =========================
@login_required
def issue_detail(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id, user=request.user)
    return render(request, "issues/issue_detail.html", {"issue": issue})


# =========================
# LOGIN REQUIRED PAGE
# =========================
def login_required_page(request):
    return render(request, "issues/login_required.html")


# =========================
# SUBMIT FEEDBACK
# =========================

def submit_feedback(request):
    if not request.user.is_authenticated:
        return HttpResponse(status=401)
    if request.method != "POST":
        return redirect("homepage")

    form = FeedbackForm(request.POST)

    if form.is_valid():
        feedback = form.save(commit=False)
        feedback.user = request.user
        feedback.save()
        messages.success(request, "Thank you for your submission.")

    return redirect("homepage")
