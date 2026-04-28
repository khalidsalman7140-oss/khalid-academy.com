from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
]


from django.contrib import admin
from django.urls import path
from . import views  # استدعاء ملف الأكواد اللي نقلته

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),  # الرابط الرئيسي يفتح دالة home
] 

path('', views.home, name='home'),
#python manage.py runserver
