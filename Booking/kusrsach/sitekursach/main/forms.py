from django import forms
from .models import Booking, Customer, Table
import re
from datetime import date



class BookingForm(forms.Form):
    name = forms.CharField(label="Имя", max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    phone = forms.CharField(label="Телефон", max_length=15, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'class': 'form-control'}))
    date = forms.DateField(label="Дата бронирования",
                           widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}))
    time = forms.TimeField(label="Время", widget=forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}))
    guests = forms.IntegerField(label="Количество гостей",
                                widget=forms.NumberInput(attrs={'class': 'form-control', 'min': 1}))

    def clean_date(self):
        booking_date = self.cleaned_data['date']
        today = date.today()

        if booking_date < today:
            raise forms.ValidationError("Нельзя выбрать прошедшую дату. Выберите дату в будущем.")

        return booking_date

    def clean_phone(self):
        phone = self.cleaned_data['phone']

        # Регулярное выражение для проверки формата телефона
        if not re.match(r'^\+?\d{10,15}$', phone):
            raise forms.ValidationError(
                "Введите корректный номер телефона. Номер должен содержать только цифры и может начинаться с '+' (например, +1234567890)."
            )

        return phone



