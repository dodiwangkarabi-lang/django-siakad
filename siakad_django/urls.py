"""
URL configuration for siakad_django project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)


urlpatterns = [
    path(
        "api/schema/",
        SpectacularAPIView.as_view(),
        name="schema",
    ),

    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(
            url_name="schema"
        ),
        name="swagger-ui",
    ),

    path(
        "api/redoc/",
        SpectacularRedocView.as_view(
            url_name="schema"
        ),
        name="redoc",
    ),
    
    # accounts
    path("api/auth/", include("accounts.auth.api.urls", namespace="auth_api")),
    
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/token/verify/", TokenVerifyView.as_view(), name="token_verify"),
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("academic/", include("academic.urls")),
    path("", include("academic.academic_urls", namespace="academic")),
    path("api/", include("core.api.urls", namespace="api")),
    path("", include("core.urls", namespace="core")),
    path("", include("penugasan.urls", namespace="penugasan")),
    # path("assessment/", include("assessment.urls")),
    path("", include("accounts.web.urls", namespace="accounts_web")),
    path("api/kelas/", include("academic.api.kelas.urls", namespace="kelas_api")),
    
    path("api/perkuliahan/", include("perkuliahan.api.urls", namespace="perkuliahan_api")),
    path("perkuliahan/", include("perkuliahan.urls", namespace="perkuliahan")),
]

# media
from django.conf import settings
from django.conf.urls.static import static

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
