from django.conf import settings
from django.db import models


class Entry(models.Model):
    """One learning log entry: what the learner did, and when."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="entries",
    )
    title = models.CharField(max_length=200)
    what_i_did = models.TextField()
    minutes_spent = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "entries"

    def __str__(self):
        return self.title
