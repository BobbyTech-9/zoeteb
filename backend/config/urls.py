from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("apps.services.urls")),
    path("api/", include("apps.projects.urls")),
    path("api/", include("apps.industries.urls")),
    path("api/", include("apps.labs.urls")),
    path("api/", include("apps.blog.urls")),
    path("api/", include("apps.team.urls")),
    path("api/", include("apps.testimonials_faq.urls")),
    path("api/", include("apps.inquiries.urls")),
    path("api/", include("apps.media_library.urls")),
    path("api/", include("apps.accounts.urls")),
    path("api/", include("apps.dashboard.urls")),
    path("api/", include("apps.core.urls")),
    path("api/", include("apps.homepage.urls")),
    # ... each subsequent phase adds one line here.
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
