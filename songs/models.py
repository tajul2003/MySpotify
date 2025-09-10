from django.db import models
import os

class Song(models.Model):
    title = models.CharField(max_length=255, blank=True) 
    created_at = models.DateTimeField(auto_now_add=True)
    audio_file = models.FileField(upload_to="songs/")
    
    def save(self, *args, **kwargs):
        if not self.title and self.audio_file:
            import os
            self.title = os.path.splitext(os.path.basename(self.audio_file.name))[0]
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        # Delete the actual file from filesystem
        if self.audio_file:
            if os.path.isfile(self.audio_file.path):
                os.remove(self.audio_file.path)
        super().delete(*args, **kwargs)

    def __str__(self):
        return f"{self.title}"
