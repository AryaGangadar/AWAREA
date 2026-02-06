from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Profile
from issues.models import Authority


# =========================
# SIGNUP
# =========================
def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("signup")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully")
        return redirect("homepage")

    return render(request, "accounts/signup.html")


# =========================
# CITIZEN LOGIN
# =========================
def login_citizen(request):
    context = {}

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            role = getattr(user.profile, "role", "").lower().strip()

            if role == "citizen":
                login(request, user)
                return redirect("homepage")
            else:
                messages.error(request, "This account is not a citizen.")
        else:
            messages.error(request, "Invalid username or password.")

        context["username"] = username

    return render(request, "accounts/user_login.html", context)


# =========================
# ADMIN LOGIN
# =========================
def login_admin(request):
    if request.method == "POST":
        admin_id = request.POST.get("admin_id")
        password = request.POST.get("password")

        user = authenticate(request, username=admin_id, password=password)

        if user and user.is_staff:
            login(request, user)
            return redirect("dashboard:admin_overview")

        messages.error(request, "Invalid admin credentials.")

    return render(request, "accounts/admin_login.html")


# =========================
# AUTHORITY LOGIN
# =========================
def login_authority(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            if Authority.objects.filter(user=user).exists():
                login(request, user)
                return redirect("dashboard:authority_dashboard")
            else:
                messages.error(request, "You are not registered as an authority")
        else:
            messages.error(request, "Invalid credentials")

    return render(request, "accounts/authority_login.html")


# =========================
# LOGOUT
# =========================
def logout_view(request):
    logout(request)
    return redirect("homepage")


# =========================
# PROFILE
# =========================
@login_required
def profile_view(request):
    avatar_choices = [f"avatars/avatar{i}.jpeg" for i in range(1, 9)]
    saved = False

    if request.method == "POST":
        selected_avatar = request.POST.get("avatar")
        if selected_avatar:
            request.user.profile.avatar = selected_avatar
            request.user.profile.save()
            saved = True

    return render(request, "accounts/profile.html", {
        "avatar_choices": avatar_choices,
        "saved": saved
    })
