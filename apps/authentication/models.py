from django.contrib.auth.models import AbstractUser, PermissionsMixin
from django.db import models
from django_softdelete.models import SoftDeleteModel
from .managers import UserManager
from rest_framework_simplejwt.tokens import RefreshToken

# Create your models here.


class User(AbstractUser, PermissionsMixin, SoftDeleteModel):
    ADMIN = "Admin"
    STAFF = "Staff"
    USER = "User"

    USER_ROLE = [(ADMIN, ADMIN), (STAFF, STAFF), (USER, USER)]

    DEFAULT_ROLE = USER

    username = models.CharField(max_length=255, unique=True)
    email = models.EmailField(max_length=255, unique=True)
    role = models.CharField(max_length=255, choices=USER_ROLE, default=DEFAULT_ROLE)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.username

    def tokens(self):
        refresh = RefreshToken.for_user(self)
        return {"refresh": str(refresh), "access": str(refresh.access_token)}
