from django.shortcuts import render, HttpResponse, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def signupPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        pass1 = request.POST.get('password1')
        pass2 = request.POST.get('password2')

        if pass1 != pass2:
            return HttpResponse('Your password is not same')
        else:
            myUser = User.objects.create_user(username, email, pass1)
            myUser.save()
            return redirect('login')

    return render(request, 'signup.html')


def loginPage(request):
    if request.method == 'POST':
        user = request.POST.get('username')
        pass1 = request.POST.get('password')

        Myuser = authenticate(request, username=user, password=pass1)

        if Myuser is not None:
            login(request, Myuser)
            return redirect('home')
        else:
            return HttpResponse('Invalid username or password')

    return render(request, 'login.html')


def logoutPage(request):
    logout(request)
    return redirect('login')

@login_required

def homePage(request):
    return render(request, 'home.html')
