from django import forms


class UserForm(forms.Form):
    name = forms.CharField(
        label="Ваше ім'я",
        min_length=2,
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Олександр',
            'pattern': r"[A-Za-zА-Яа-яЁёІіЇїЄєҐґ'’\- ]+",
            'title': "Лише літери, пробіл, дефіс та апостроф",
            'autocomplete': 'given-name',
        })
    )

    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'name@example.com',
            'autocomplete': 'email',
        })
    )

    password = forms.CharField(
        label="Пароль",
        min_length=8,
        max_length=128,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'pattern': r'(?=.*[A-Za-z])(?=.*\d).{8,}',
            'title': 'Мінімум 8 символів, хоча б одна літера і одна цифра',
            'autocomplete': 'new-password',
        })
    )

    password_confirm = forms.CharField(
        label="Підтвердіть пароль",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'autocomplete': 'new-password',
        })
    )
class LoginForm(forms.Form):
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'name@example.com',
            'autocomplete': 'email',
        })
    )

    password = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'autocomplete': 'current-password',
        })
    )