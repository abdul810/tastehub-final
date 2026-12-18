from django.contrib import admin
from .models import *
admin.site.register(Profile)
admin.site.register(Category)
admin.site.register(MenuItem)
admin.site.register(RestaurantTable)
admin.site.register(TableBooking)
admin.site.register(Review)