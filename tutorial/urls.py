from django.contrib import admin
from django.urls import include, path
from rest_framework import routers
from django.conf import settings
from django.conf.urls.static import static

from quickstart import views
from quickstart.views import CustomAuthToken, RegisterView, me, LogoutView, ResetTokenView

router = routers.DefaultRouter()
router.register(r"users", views.UserViewSet)
router.register(r"groups", views.GroupViewSet)

# Wire up our API using automatic URL routing.
# Additionally, we include login URLs for the browsable API.
urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include(router.urls)),
    path('', include('quickstart.urls')),
    path("api-auth/", include("rest_framework.urls", namespace="rest_framework")),
    path('api-token-auth/', CustomAuthToken.as_view(), name='api_token_auth'),
    path('register/', RegisterView.as_view(), name='register'),
    path("me/", me, name="me"),
    path("logout/", LogoutView.as_view(), name='logout'),
    path("reset-token/", ResetTokenView.as_view(), name='reset_token'),
    path('api/v1/', include('quickstart.urls')),
    path('api/v1/auth/login/', CustomAuthToken.as_view(), name='api_v1_login'),
    path('api/v1/auth/register/', RegisterView.as_view(), name='api_v1_register'),
    path('api/v1/auth/me/', me, name='api_v1_me'),
    path('api/v1/auth/logout/', LogoutView.as_view(), name='api_v1_logout'),
    path('api/v1/auth/reset-token/', ResetTokenView.as_view(), name='api_v1_reset_token'),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)