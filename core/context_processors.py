from django.conf import settings


def google_maps_api_key(request):
    """Inject Google Maps API key from settings into templates."""
    return {"GOOGLE_MAPS_API_KEY": getattr(settings, "GOOGLE_MAPS_API_KEY", "")}
