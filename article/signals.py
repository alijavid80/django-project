# signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Article
from django.db.models import F
from django.contrib.auth.models import User
from django.conf import settings

@receiver(post_save, sender=Article)
def update_article_status(sender, instance, created, **kwargs):
    """
    A signal receiver which updates the status field every time
    a new Article object is created.
    """
    if created:
        # Set the initial value of status to "wait_for_admin"
        instance.status = "wait_for_admin"
        instance.save(update_fields=['status'])
        
        users_with_email = User.objects.exclude(email__isnull=True)

        # Send email to each user with an email address
        for user in users_with_email:
            user.email_user(
                'New Article published',
                f'A new article created with this subject {instance.subject}.',
                settings.EMAIL_HOST_USER,
            )


