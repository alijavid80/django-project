from django.db import models

from django.contrib.auth.models import User

class Article(models.Model):
    ARTICLE_STATUS_CHOICES = [
        ('created', 'Created'),
        ('wait_for_admin', 'Waiting for Admin'),
        ('published', 'Published'),
    ]

    avatar = models.ImageField(blank=True, default="default.jpg", null=True)
    subject = models.CharField(max_length=50, unique=True)
    content = models.TextField()
    writer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='article')
    status = models.CharField(max_length=20, choices=ARTICLE_STATUS_CHOICES, default='created')

    updating = models.BooleanField(default=False)
    deleting = models.BooleanField(default=False)


    def __str__(self):
        return self.subject
