from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User, auth
from django.db.models import Q
from .models import Profile, Category, MenuItem, RestaurantTable, TableBooking, Review
from .forms import MenuItemForm, CategoryForm, TableBookingForm, BookingStatusForm
import ollama


def homefn(request):
    categories = Category.objects.all()
    items = MenuItem.objects.all()
    pro = Profile.objects.all()
    return render(request, 'home.html', {'categories': categories, 'items': items, 'pro': pro})


def registerfn(request):
    if request.method == 'GET':
        return render(request, 'register.html')
    else:
        u = request.POST['uname']
        f = request.POST['fname']
        l = request.POST['lname']
        e = request.POST['em']
        p1 = request.POST['psw1']
        p2 = request.POST['psw2']
        r = request.POST['role']
        if p1 == p2:
            if User.objects.filter(username=u).exists():
                return render(request, 'register.html', {'er': 'username already taken'})
            elif User.objects.filter(email=e).exists():
                return render(request, 'register.html', {'er': 'email already taken'})
            else:
                new_user = User.objects.create_user(username=u, first_name=f, last_name=l, email=e, password=p1)
                Profile.objects.create(user=new_user, role=r)
                return redirect('/login/')
        else:
            return render(request, 'register.html', {'er': 'password not matching'})


def loginfn(request):
    if request.method == 'POST':
        u = request.POST['uname']
        p1 = request.POST['psw1']
        x = auth.authenticate(username=u, password=p1)
        if x:
            auth.login(request, x)
            return redirect('/dashboard/')
        else:
            return render(request, 'login.html', {'er': 'Invalid username or password'})
    else:
        return render(request, 'login.html')


def logoutfn(request):
    auth.logout(request)
    return redirect('/login/')


def dashboardfn(request):
    p = Profile.objects.all()
    bookings = TableBooking.objects.all()
    my_bookings = TableBooking.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {'pro': p, 'bookings': bookings, 'my_bookings': my_bookings})


def add_menu_item(request):
    if request.method == 'POST':
        f = MenuItemForm(request.POST, request.FILES)
        if f.is_valid():
            item = f.save(commit=False)
            res = ollama.chat(model='llama3.2:1b', messages=[
                {'role': 'user', 'content': f'Write a short appetizing food description for {item.name}'}
            ])
            item.description = res['message']['content']
            item.save()
            return redirect('/home/')
        else:
            return render(request, 'add_menu_item.html', {'fm': f})
    else:
        f = MenuItemForm()
        return render(request, 'add_menu_item.html', {'fm': f})


def edit_menu_item(request, item_id):
    x = MenuItem.objects.get(id=item_id)
    if request.method == 'POST':
        f = MenuItemForm(request.POST, request.FILES, instance=x)
        if f.is_valid():
            f.save()
            return redirect('/home/')
        else:
            return render(request, 'edit_menu_item.html', {'fm': f})
    else:
        f = MenuItemForm(instance=x)
        return render(request, 'edit_menu_item.html', {'fm': f})


def delete_menu_item(request, item_id):
    x = MenuItem.objects.get(id=item_id)
    if request.method == 'POST':
        x.delete()
        return redirect('/home/')
    else:
        return render(request, 'delete_item.html', {'item': x})


def book_table(request):
    if request.method == 'POST':
        f = TableBookingForm(request.POST)
        if f.is_valid():
            x = f.save(commit=False)
            x.user = request.user
            x.save()
            return redirect('/dashboard/')
        else:
            return render(request, 'book_table.html', {'fm': f})
    else:
        f = TableBookingForm()
        return render(request, 'book_table.html', {'fm': f})


def update_booking_status(request, b_id):
    x = TableBooking.objects.get(id=b_id)
    if request.method == 'POST':
        f = BookingStatusForm(request.POST, instance=x)
        if f.is_valid():
            f.save()
            return redirect('/dashboard/')
        else:
            return render(request, 'update_status.html', {'fm': f})
    else:
        f = BookingStatusForm(instance=x)
        return render(request, 'update_status.html', {'fm': f})


def searchfn(request):
    x = request.GET['qw']
    items = MenuItem.objects.filter(Q(name__icontains=x) | Q(description__icontains=x))
    pro = Profile.objects.all()
    return render(request, 'home.html', {'items': items, 'pro': pro})