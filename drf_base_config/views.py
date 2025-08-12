"""Views principais do sistema."""

from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.generic import TemplateView

from drf_base_config.settings import LOGOUT_REDIRECT_URL


@ensure_csrf_cookie
def frontend_index(request, *args, **kwargs):
    """Renderiza a página inicial do frontend."""
    return render(
        request,
        template_name="index.html",
    )


@login_required
def user_logout(request):
    """Realiza o logout do usuário."""
    logout(request)
    return redirect(LOGOUT_REDIRECT_URL)


class AdminRequiredMixin(LoginRequiredMixin):
    """Verify that the current user is superuser."""

    def dispatch(self, request, *args, **kwargs):
        """Verifica se o usuário é superusuário antes de processar a requisição."""
        if not request.user.is_superuser:
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)


class CustomTemplateView(AdminRequiredMixin, TemplateView):
    """Template view customizada que requer privilégios de administrador."""

    pass
