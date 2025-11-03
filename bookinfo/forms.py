from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Comment
import re


# forms.py
class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Foydalanuvchi nomi yoki email'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Parol'
        })
    )
    def clean_username(self):
        username = self.cleaned_data['username']
        if not (4 <= len(username) <= 20):
            raise forms.ValidationError("Username uzunligi 4–20 belgidan iborat bo‘lishi kerak.")
        if not re.fullmatch(r"[A-Za-z0-9_]+", username):
            raise forms.ValidationError("Username faqat harf, raqam va pastki chiziq (_) dan iborat bo‘lishi kerak.")
        return username

    def clean_password(self):
        password = self.cleaned_data['password']
        if not (4 <= len(password) <= 20):
            raise forms.ValidationError("Password uzunligi 4–20 belgidan iborat bo‘lishi kerak.")
        return password


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=30,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Ismingiz'})
    )
    last_name = forms.CharField(
        max_length=30,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Familiyangiz'})
    )
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Foydalanuvchi nomi'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email'})
    )

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password1', 'password2']


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name', 'text']  # "name" bor!
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ismingiz (ixtiyoriy)'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Izohingizni yozing...',
                'rows': 4
            }),
        }
        labels = {
            'name': 'Ism',
            'text': 'Izoh',
        }

    # Agar user kirgan bo‘lsa, name ni yashirish
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user and user.is_authenticated:
            self.fields['name'].widget = forms.HiddenInput()
            self.fields['name'].required = False