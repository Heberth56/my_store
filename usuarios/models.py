from django.db import models

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager


class UsuarioManager(BaseUserManager):
    def create_user(self, email, username, nombres, password=None):
        usuario = self.model(
            username=username,
            nombres=nombres,
            email=self.normalize_email(email)
        )


class Usuarios(AbstractBaseUser):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=250)
    nombres = models.CharField(max_length=100)
    cedula = models.CharField(max_length=10)
    email = models.EmailField(max_length=250)
