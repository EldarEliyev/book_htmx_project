from django.urls import path
from . import views

urlpatterns = [
    # Əsas səhifə - bütün kitabları göstərir
    path('', views.book_list, name='index'),
    
    # Yeni kitab əlavə edən HTMX ünvanı
    path('add/', views.add_book, name='add_book'),
    
    # Kitabı silən HTMX ünvanı (ID ilə)
    path('delete/<int:pk>/', views.delete_book, name='delete_book'),
]