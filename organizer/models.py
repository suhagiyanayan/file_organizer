from django.db import models

# Create your models here.
class FileAction(models.Model):
    original_path = models.TextField()
    new_path = models.TextField()
    action_type = models.CharField(max_length=20, default='move')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.original_path} -> {self.new_path}"