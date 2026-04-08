from django.contrib import admin
from django.urls import path, include # include əlavə etməyi unutma

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('books.urls')), # 'books' sənin app adındırsa belə yazılır
]