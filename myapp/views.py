from turtle import home
from django.shortcuts import render, redirect
from myapp.forms import SignUpForm,LoginForm
from myapp.forms import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import PasswordChangeForm
# Create your views here.


def signup_view(request):
    form = SignUpForm()
    if request.method  == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request,"User is created successfully")
            return redirect("login")
    return render(request, "myapp/signup.html",{"form":form})

@login_required
def home_view(request):
    return render(request, "myapp/home.html")


def about_view(request):
    return render(request, "myapp/about.html")

@login_required
def recent_view(request):
    return render(request, "myapp/recent.html")


def login_view(request):
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            u = form.cleaned_data['username']
            p = form.cleaned_data['password']
            user = authenticate(username = u,password = p)
        if user:
            login(request,user)
            messages.success(request,"Logged in successfully...")
            return redirect('home')
        else:
            messages.warning(request,"Invalid username and password")
    return render(request, "myapp/login.html",{"form":form})


def logout_view(request):
    logout(request)
    messages.success(request,"Logged out successfully...")
    return redirect('login')

def new_password(request):
    if request.method == "POST":
        form = PasswordChangeForm(user= request.user, data = request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Password has changed successfully")
            return redirect('home') 
    else: 
        form = PasswordChangeForm(user = request.user)
    return render(request, "myapp/change_password.html", {"form": form})