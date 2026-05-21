from django.db import models
from article.models import Article

class Comment(models.Model):
    username = models.CharField(max_length=50)
    subject = models.CharField(max_length=50)
    content = models.TextField()
    is_published = models.BooleanField(default=False)
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments')

    def __str__(self):
        return self.subject
