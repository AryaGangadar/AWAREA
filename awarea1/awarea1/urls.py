from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

urlpatterns = [
    # Language switch endpoint (DO NOT put inside i18n_patterns)
    path('i18n/', include('django.conf.urls.i18n')),
]

# All user-facing pages go inside i18n_patterns
urlpatterns += i18n_patterns(
    path('', include('issues.urls')),             # Home
    path('accounts/', include('accounts.urls')),  # Signup/Login
    path('dashboard/', include('dashboard.urls')),
    path('admin/', admin.site.urls),
)

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
