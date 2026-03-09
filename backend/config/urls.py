#[ProjectName]/backend/config/urls.py

from django.urls import path
from django.urls import include
from django.conf import settings
from django.http import JsonResponse
from django.conf.urls.static import static

def health(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path('', include('myapp.urls')),  # Include app-level URLs
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)