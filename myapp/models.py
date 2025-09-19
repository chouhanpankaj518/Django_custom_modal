from django.db import models
from django.contrib.auth.models import BaseUserManager , AbstractBaseUser , PermissionsMixin

class customusermanager(BaseUserManager):
    def create_user(self , number , password=False , **extra_fields):
        if not number:
            raise ValueError("number is required")
        user = self.model(number = number ,**extra_fields)
        user.set_password(password)
        user.save()
        return user
    
    def create_superuser(self , number , password ,**extra_fields):
        extra_fields.setdefault('is_active',True)
        extra_fields.setdefault('is_staff',True)
        extra_fields.setdefault('is_superuser',True)

        return self.create_user(number ,password , **extra_fields)

class custom(AbstractBaseUser , PermissionsMixin): 
    number = models.CharField(max_length=15, unique=True)
    password = models.CharField(max_length=8)
    First_name = models.CharField(max_length=100, null=True, blank=True)
    Last_name = models.CharField(max_length=150 , null=True, blank=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=True)

    objects=customusermanager()
    USERNAME_FIELD = 'number'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.number
    

 
