from django.contrib import admin
from .models import Event, Profile, Reservation, RestaurantTable, Review


@admin.register(RestaurantTable)
class TableAdmin(admin.ModelAdmin):
    list_display = ('number', 'seats', 'zone')


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('user', 'table', 'date', 'time', 'guests')
    list_filter = ('date',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'rating', 'created_at')


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'time', 'price')


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'bonus_points')

# Register your models here.
