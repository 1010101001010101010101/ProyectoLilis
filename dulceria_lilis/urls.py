from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core.views import dashboard, pendientes
# importa la custom login
from accounts.views import CustomLoginView



urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/login/', CustomLoginView.as_view(), name='login'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('organizations/', include('organizations.urls')),
    path('dashboard/', dashboard, name='dashboard'),  # agrega esta línea
    path('pendientes/', pendientes, name='pendientes'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
