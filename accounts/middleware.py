# accounts/middleware.py
import time
from django.utils import timezone
from django.conf import settings
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth import logout

class AutoLogoutMiddleware:
    """
    Cierra la sesión automáticamente si el usuario estuvo inactivo
    más de AUTO_LOGOUT_DELAY segundos (por defecto 600 = 10min).
    """
    def __init__(self, get_response):
        self.get_response = get_response
        # segundos de inactividad antes de logout (configurable)
        self.timeout = getattr(settings, 'AUTO_LOGOUT_DELAY', 600)

    def __call__(self, request):
        # ignorar usuarios anónimos
        if not request.user.is_authenticated:
            return self.get_response(request)

        path = request.path_info or ''

        # evitar bucles en las rutas de auth y servir estáticos/medias
        if path.startswith('/accounts/login') or path.startswith('/accounts/logout') \
           or path.startswith(settings.STATIC_URL) or path.startswith(settings.MEDIA_URL):
            # actualizar last_activity aquí también para que la ruta de login/logout no cause timeout inmediato
            request.session['last_activity'] = int(time.time())
            return self.get_response(request)

        last = request.session.get('last_activity')
        now = int(time.time())

        if last is not None:
            elapsed = now - int(last)
            if elapsed > self.timeout:
                # cerrar sesión y redirigir al login con mensaje
                logout(request)
                # eliminar last_activity por si queda
                request.session.pop('last_activity', None)
                messages.warning(request, "Sesión cerrada por inactividad (10 minutos).")
                return redirect('login')

        # actualizar la última actividad
        request.session['last_activity'] = now
        return self.get_response(request)
