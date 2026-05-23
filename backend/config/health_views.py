import hmac
import ipaddress

from django.conf import settings
from django.http import Http404
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from health_check.views import HealthCheckView


@method_decorator(csrf_exempt, name="dispatch")
class SecretProtectedHealthCheckView(HealthCheckView):
    required_header = "X-Health-Check-Key"
    http_method_names = ["get", "head", "options"]

    def _get_client_ip(self, request) -> str:
        if settings.HEALTH_CHECK_TRUST_X_FORWARDED_FOR:
            forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR", "")
            if forwarded_for:
                return forwarded_for.split(",", 1)[0].strip()
        return request.META.get("REMOTE_ADDR", "").strip()

    def _is_allowed_ip(self, request) -> bool:
        client_ip = self._get_client_ip(request)
        if not client_ip:
            return False

        try:
            client_address = ipaddress.ip_address(client_ip)
        except ValueError:
            return False

        for allowed_range in settings.HEALTH_CHECK_ALLOWED_IPS:
            if client_address in ipaddress.ip_network(allowed_range, strict=False):
                return True
        return False

    def dispatch(self, request, *args, **kwargs):
        provided_key = request.headers.get(self.required_header, "")
        if not hmac.compare_digest(provided_key, settings.HEALTH_CHECK_SECRET_KEY):
            raise Http404("Not found")
        if not self._is_allowed_ip(request):
            raise Http404("Not found")
        return super().dispatch(request, *args, **kwargs)
