from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class ProfileModel(models.Model):
  user = models.OneToOneField(User, on_delete=models.CASCADE) # models.CASCADE
  profile_pic = models.ImageField(upload_to="profile_pics/", blank=True, null=True)