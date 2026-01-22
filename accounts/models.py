from django.db import models
from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser


class CustomUserManager(BaseUserManager):
    def create_user(self, password, **kwargs):
        user = self.model(password = password, **kwargs)
        user.set_password(password)
        user.save()
        return user

    def create(self, password, **kwargs):
        return self.create_user(**kwargs) 
    
    def create_superuser(self, password, **kwargs):
        user = self.create_user(password=password, **kwargs)
        user.set_password(password)
        user.is_superuser = True
        user.is_active = True
        user.is_staff = True
        user.save()
        return user
    
class CastomUser(AbstractUser):
    bio = models.TextField(max_length=500, blank=True)
    phone_namber = models.CharField(max_length=15, blank=True)
    birth_date = models.DateField(null=True, blank=True, help_text="Format: YYYY-MM-DD")
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    objects = CustomUserManager()
    def __str__(self):
        return self.username