from django.shortcuts import render, redirect

from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages

from .forms import CastomUserCreationForm
from .models import CastomUser

def index(request):
    users = CastomUser.objects.all()
    return render(request, "accounts/index.html", {"users": users})


def register_views(request):
    if request.method == 'POST':
        form = CastomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect ('index')
    else:
        form = CastomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def logout_view(request):
    username = request.user.username
    logout(request)
    messages.info(request, f'Вы успешно вышли из системы. До свидания, {username}!')
    return redirect('index')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.username}! Вы успешно вошли в систему.')
            return redirect('index')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль. Пожалуйста, попробуйте снова.')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})