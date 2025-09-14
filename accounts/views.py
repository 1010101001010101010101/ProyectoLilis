# accounts/views.py
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.contrib import messages
from django.shortcuts import redirect


class CustomLoginView(LoginView):
    template_name = "registration/login.html"  # tu template actual
    redirect_authenticated_user = False  # no redirigir automáticamente

    def dispatch(self, request, *args, **kwargs):
        # Si el usuario ya está autenticado: cerramos sesión y volvemos al login
        if request.user.is_authenticated:
            logout(request)
            messages.info(request, "Se cerró la sesión automáticamente al acceder a la página de login.")
            # Redirigimos al login; el siguiente request será de usuario anónimo
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)


def csrf_failure(request, reason=""):
    """
    Handler para fallos CSRF: redirige al login con mensaje en lugar de mostrar 403 crudo.
    Configura en settings.py: CSRF_FAILURE_VIEW = 'accounts.views.csrf_failure'
    """
    messages.warning(request, "Sesión expirada o token inválido. Por favor inicia sesión de nuevo.")
    return redirect('login')
