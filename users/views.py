from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .models import CustomUser

def login_view(request): return render(request, 'users/login.html')
def register_view(request): return render(request, 'users/register.html')
def logout_view(request): 
    logout(request)
    return redirect('home')
def profile_view(request, username): return render(request, 'users/profile.html')

def edit_profile(request):
    if request.method == 'POST':
        # Change user's locality to the submitted form value
        new_locality = request.POST.get('locality')
        if new_locality:
            request.user.locality = new_locality
            request.user.save()
            messages.success(request, f"Successfully moved to {new_locality}!")
        return redirect('home')
    return render(request, 'users/edit_profile.html')
