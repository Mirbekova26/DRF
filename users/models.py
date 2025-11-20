from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField(unique=True)
    is_email_verified = models.BooleanField(default=False)
    confirmation_code = models.CharField(max_length=6, blank=True, null=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']  # для createsuperuser

    def save(self, *args, **kwargs):
        # Новые обычные пользователи неактивны
        if not self.pk and not self.is_superuser:
            self.is_active = False

        # Суперюзер всегда активен
        if self.is_superuser:
            self.is_active = True
            self.is_email_verified = True

        super().save(*args, **kwargs)

    def __str__(self):
        return self.email

