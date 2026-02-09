import re
from django.contrib.auth.models import User
from django import forms


class SignUpForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ("username", "email", "password")
        help_texts = {"username": None}

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email Already exists")
        elif not email.lower().endswith("@gmail.com"):
            raise forms.ValidationError("Only gmail are allowed")
        return email

    def clean_username(self):
        username = self.cleaned_data["username"]
        if len(username) < 5:
            raise forms.ValidationError("Username must be atleast 5 characters")
        return username

    def clean_password(self):
        password = self.cleaned_data["password"]
        if (
            len(password) < 8
            or not (re.search("\d", password))
            or not (re.search("\w", password))
            or not (re.search("\W", password))
        ):
            raise forms.ValidationError(
                "Password must contaion atlest 8 characters"
                "Must contain 1 uppercase, 1 digit and special character"
            )

        return password


class LoginForm(forms.Form):
    username = forms.CharField(max_length=50)
    password = forms.CharField(widget=forms.PasswordInput)
