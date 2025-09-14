from django.db import models

class Organization(models.Model):
    name = models.CharField(max_length=120, unique=True)
    rut = models.CharField(max_length=20, blank=True, null=True)  # opcional para Chile
    address = models.CharField(max_length=250, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
