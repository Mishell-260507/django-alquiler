from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Alquiler

@receiver(post_save, sender=Alquiler)
def log_alquiler(sender, instance, created, **kwargs):
    if created:
        print(f"Nuevo alquiler: {instance}")