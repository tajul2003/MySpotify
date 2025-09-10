from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import Song
import os

@receiver(post_delete, sender=Song)
def delete_song_file(sender, instance, **kwargs):
    if instance.audio_file:
        try:
            # Ensure file is closed before deleting
            instance.audio_file.close()
            if os.path.isfile(instance.audio_file.path):
                os.remove(instance.audio_file.path)
        except Exception as e:
            print(f"Error deleting file: {e}")
