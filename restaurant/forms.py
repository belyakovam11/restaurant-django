from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Reservation, Review


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(label='Имя', max_length=30)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'password1', 'password2')


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ('table', 'date', 'time', 'guests', 'comment')
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            'comment': forms.Textarea(attrs={'rows': 3}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ('rating', 'text')
        widgets = {
            'rating': forms.HiddenInput(),
            'text': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Расскажите о вашем визите'}),
        }
