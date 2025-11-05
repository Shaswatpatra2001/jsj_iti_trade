from django.urls import path, include
from django.views.generic import RedirectView
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="JSJ Card ITI Trade API",
        default_version='v1',
        description="API documentation for JSJ Card ITI Trade integration",
        terms_of_service="https://www.jsjcard.com/terms/",
        contact=openapi.Contact(email="api@jsjcard.com"),
        license=openapi.License(name="JSJ Card License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('', RedirectView.as_view(url='/swagger/', permanent=False)),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('api/v1/', include('iti_trade.urls')),
]