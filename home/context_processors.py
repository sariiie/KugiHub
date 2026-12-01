from django.db.models import Q

from core.models import Message


def unread_messages(request):
    """Number of unread chat messages, shown as a badge in the sidebar."""
    user = getattr(request, 'user', None)
    if user is None or not user.is_authenticated or user.role == 'admin':
        return {}
    count = (Message.objects.filter(read_at__isnull=True)
             .filter(Q(application__worker_id=user.pk) | Q(application__job__employer_id=user.pk))
             .exclude(sender=user)
             .count())
    return {'unread_messages': count}
