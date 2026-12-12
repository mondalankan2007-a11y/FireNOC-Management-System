from .models import Notification


def unread_notifications(request):
    """Provide unread notification count for authenticated users."""
    if request.user.is_authenticated:
        try:
            count = Notification.objects.filter(user=request.user, is_read=False).count()
        except Exception:
            count = 0
        return {'unread_notifications_count': count}
    return {'unread_notifications_count': 0}
