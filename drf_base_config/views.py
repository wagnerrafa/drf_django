from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt, ensure_csrf_cookie

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from drf_base_config.settings import LOGOUT_REDIRECT_URL


@ensure_csrf_cookie
def frontend_index(request, *args, **kwargs):
    return render(
        request,
        template_name='index.html',
    )


@login_required
@method_decorator(csrf_exempt)
def user_logout(request, *args, **kwargs):
    logout(request)
    return redirect(LOGOUT_REDIRECT_URL)


class AdminRequiredMixin(LoginRequiredMixin):
    """Verify that the current user is superuser."""

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_superuser:
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)


class CustomTemplateView(AdminRequiredMixin, TemplateView):
    pass
