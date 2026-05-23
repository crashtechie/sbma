"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from config.auth_views import LogoutView
from config.health_views import SecretProtectedHealthCheckView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("admin/", admin.site.urls),
    path(
        "health",
        SecretProtectedHealthCheckView.as_view(
            checks=[
                "health_check.Database",
                "health_check.Cache",
                "health_check.Storage",
                "health_check.contrib.psutil.Disk",
            ]
        ),
        name="health_check_no_slash",
    ),
    path(
        "health/",
        SecretProtectedHealthCheckView.as_view(
            checks=[
                "health_check.Database",
                "health_check.Cache",
                "health_check.Storage",
                "health_check.contrib.psutil.Disk",
            ]
        ),
        name="health_check",
    ),
    path("api/v1/auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path(
        "api/v1/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"
    ),
    path("api/v1/auth/logout/", LogoutView.as_view(), name="token_logout"),
    path(
        "api/v1/health",
        SecretProtectedHealthCheckView.as_view(
            checks=[
                "health_check.Database",
                "health_check.Cache",
                "health_check.Storage",
            ]
        ),
        name="api_health_check_no_slash",
    ),
    path(
        "api/v1/health/",
        SecretProtectedHealthCheckView.as_view(
            checks=[
                "health_check.Database",
                "health_check.Cache",
                "health_check.Storage",
            ]
        ),
        name="api_health_check",
    ),
]
