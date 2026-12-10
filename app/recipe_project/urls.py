from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),

    # create the schema for us
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # use the schema to create a swagger UI
    path(
        'api/docs/',
        SpectacularSwaggerView.as_view(url_name='schema'),
        name='api-docs'
    ),
]
