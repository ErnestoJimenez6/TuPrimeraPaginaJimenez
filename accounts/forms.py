from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

class SignUpForm(UserCreationForm):
    email=forms.EmailField(required=True)
    class Meta:
        model=User
        fields=(
            "username",
            "email",
            "password1",
            "password2"
        )

class ProfileForm(forms.ModelForm):
    class Meta:
        model=Profile
        fields=(
            "avatar",
            "bio",
            "birth_date"
        )
        widgets={
            "bio":forms.Textarea(
                attrs={
                    "rows":3,
                    "class":"form-control"
                }
            ),
            "birth_date":forms.DateInput(
                attrs={
                    "type":"date",
                    "class":
                    "form-control"
                }
            ),
            "avatar":forms.ClearableFileInput(
                attrs={"class":"form-control"}
            ),
        }
        labels={
            "avatar":"Foto de perfil",
            "bio":"Biografía",
            "birth_date":"Fecha de nacimiento",
        }
        help_texts={
            "bio":"Escribí algo breve sobre vos o tus intereses.",
        }