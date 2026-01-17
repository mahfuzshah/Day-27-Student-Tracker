from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import *

def registerPage(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        student_name=request.POST.get('student_name')
        student_id=request.POST.get('student_id')
        
        user_exists = UserModel.objects.filter(username=username).exists()
        email_exists = UserModel.objects.filter(email=email).exists()
        
        if user_exists and email_exists:
            messages.warning(request, 'Username or Email Exists')
            return redirect('register')
        if password == confirm_password:
            UserModel.objects.create_user(
                username = username,
                email = email,
                password = password,
                student_name = student_name,
                student_id = student_id,
            )
            messages.success(request, 'Account Created Successfully')
            return redirect('login')
        else:
            messages.warning(request, 'Password do not Match')
            return redirect('register')

    return render(request, 'auth/register.html')


def loginPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user:
            login(request, user)
            messages.success(request, 'Login Successfully')
            return redirect('dashboard')
        else:
            messages.warning(request, 'Invalid Credentials')
    
    return render(request, 'auth/login.html')

@login_required
def dashboardPage(request):

    return render(request, 'auth/dashboard.html')


@login_required
def logoutPage(request):
    logout(request)
    messages.success(request, 'Logout Successfully')
    return redirect('login')
