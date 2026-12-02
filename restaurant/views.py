from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.shortcuts import redirect, render

from .forms import RegisterForm, ReservationForm, ReviewForm
from .models import Event, RestaurantTable, Review


def home(request):
    events = Event.objects.all().order_by('date')[:3]
    reviews = Review.objects.select_related('user').order_by('-created_at')[:3]
    return render(request, 'restaurant/home.html', {'events': events, 'reviews': reviews})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.first_name = form.cleaned_data['first_name']
            user.save()
            login(request, user)
            return redirect('profile')
    else:
        form = RegisterForm()
    return render(request, 'restaurant/register.html', {'form': form})


@login_required
def reserve(request):
    tables = RestaurantTable.objects.all().order_by('number')
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.user = request.user
            reservation.save()
            request.user.profile.bonus_points += 100
            request.user.profile.save()
            return redirect('profile')
    else:
        form = ReservationForm()
    return render(request, 'restaurant/reserve.html', {'form': form, 'tables': tables})


@login_required
def profile(request):
    reservations = request.user.reservation_set.select_related('table').order_by('-date', '-time')
    return render(request, 'restaurant/profile.html', {'reservations': reservations})


@login_required
def add_review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.save()
            request.user.profile.bonus_points += 50
            request.user.profile.save()
            return redirect('home')
    else:
        form = ReviewForm(initial={'rating': 5})
    return render(request, 'restaurant/review.html', {'form': form})
