from django.contrib import messages
from django.shortcuts import render, redirect
from register.form import *
from register.models import *


def register(request):
    # уже зарегистрирован (есть в сессии), показываем инфо
    if request.session.get('user_id'):
        return redirect('info')

    if request.method == 'POST':
        form = UserForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data['name'].strip()
            email = form.cleaned_data['email'].lower().strip()
            password = form.cleaned_data['password']
            password_confirm = form.cleaned_data['password_confirm']

            if password != password_confirm:
                form.add_error('password_confirm', 'Паролі не співпадають.')
                messages.error(request, 'Паролі не співпадають.')

            elif User.objects.filter(email=email).exists():
                form.add_error('email', 'Цей email вже зареєстрований.')
                messages.error(request, 'Акаунт з таким email вже існує.')

            else:
                user = User(name=name, email=email)
                user.set_password(password)
                user.save()
                request.session['user_id'] = user.id  # запоминаем пользователя
                messages.success(request, f'Акаунт створено! Вітаємо, {user.name}.')
                return redirect('info')
        else:
            messages.error(request, 'Перевірте правильність заповнення форми.')
    else:
        form = UserForm()

    return render(request, 'register.html', {'form': form})


def info(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('register')

    user = User.objects.filter(id=user_id).first()
    if user is None:
        # пользователя удалили из базы, чистим сессию
        request.session.flush()
        return redirect('register')

    return render(request, 'info.html', {'user': user})


def logout_view(request):
    request.session.flush()
    return redirect('register')

def login_view(request):
    # уже залогинен — сразу на info
    if request.session.get('user_id'):
        return redirect('info')

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email'].lower().strip()
            password = form.cleaned_data['password']

            user = User.objects.filter(email=email).first()

            if user is None:
                form.add_error('email', 'Користувача з таким email не знайдено.')
                messages.error(request, 'Невірний email або пароль.')
            elif not user.check_password(password):
                form.add_error('password', 'Невірний пароль.')
                messages.error(request, 'Невірний email або пароль.')
            else:
                request.session['user_id'] = user.id
                messages.success(request, f'Вітаємо, {user.name}!')
                return redirect('info')
        else:
            messages.error(request, 'Перевірте правильність заповнення форми.')
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})