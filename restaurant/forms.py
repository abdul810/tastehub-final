from django import forms
from .models import MenuItem, Category, TableBooking

class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = '__all__'

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'

class TableBookingForm(forms.ModelForm):
    class Meta:
        model = TableBooking
        exclude = ['user', 'status', 'created_at']

class BookingStatusForm(forms.ModelForm):
    class Meta:
        model = TableBooking
        fields = ['status']