"""
URL configuration for tastehub project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from restaurant.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', homefn),
    path('home/', homefn),
    path('register/', registerfn),
    path('login/', loginfn),
    path('logout/', logoutfn),
    path('dashboard/', dashboardfn),
    path('add-item/', add_menu_item),
    path('edit-item/<int:item_id>/', edit_menu_item),
    path('delete-item/<int:item_id>/', delete_menu_item),
    path('book-table/', book_table),
    path('update-status/<int:b_id>/', update_booking_status),
    path('search/', searchfn),
]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

