from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login
from django.contrib.auth.decorators import login_required
from . import forms
from .models import ProfileModel

# Create your views here.

def register(request):
  if request.method=="POST":
    user_form = forms.UserRegisterForm(request.POST)
    profile_form = forms.ProfileForm(request.POST,request.FILES)
    if user_form.is_valid() and profile_form.is_valid():
      u = user_form.save()
      profile = profile_form.save(commit=False)
      # profile_form.user = u
      # profile_form.save()
      profile.user=u
      profile.save()
      return redirect("login")

  

                      

      
  else:
    print("register html")
    user_form = forms.UserRegisterForm()
    profile_form = forms.ProfileForm()
  return render(request, "register.html" , { "user_form" : user_form , "profile_form":profile_form})

def user_login(request): # dont name this as login() because there is in-built has same name belwo will clash
  if request.method=="POST":
    username = request.POST.get('username')
    password = request.POST.get('password')
    user = authenticate(request,username = username,password = password)
    if user:
      login(request,user)# adds request.session,request.user(empyty otherwise if it is a open end point)
      return redirect("index")
    else:
      print("Bilal")
  return render(request,"login.html")

@login_required
def index(request): # we need to get the user and pass it to the index to get user related data in profile_data(profile_pic)
  user_profile = ProfileModel.objects.get(user = request.user) # request.user not username
  return render(request,"index.html",{"up":user_profile})
