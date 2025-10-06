from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import ProfileModel
from django import forms

class UserRegisterForm(UserCreationForm):

  class Meta:
    model = User
    fields = ['username','password1','password2']

class ProfileForm(forms.ModelForm):
  class Meta:
    model = ProfileModel
    fields = ['profile_pic']