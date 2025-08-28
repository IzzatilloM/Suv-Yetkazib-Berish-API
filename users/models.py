from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator

class User(AbstractUser):
    working_time = models.TimeField()
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(20), MaxValueValidator(50)])
