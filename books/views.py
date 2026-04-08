from django.shortcuts import render
from django.http import HttpResponse
from .models import Book 

def book_list(request):
    # Əgər modelində 'added_at' yazmısansa, bura 'added_at' olmalıdır. 
    # Əgər heç bir tarix sahəsi yoxdursa, sadəcə Book.objects.all() yaz.
    books = Book.objects.all().order_by('-id') # Ən son əlavə olunanı başda göstərmək üçün '-id' ən etibarlısıdır
    return render(request, 'index.html', {'books': books})

def add_book(request):
    title = request.POST.get('title')
    author = request.POST.get('author') # Müəllifi də götürək
    
    if title:
        book = Book.objects.create(title=title, author=author)
        return render(request, 'partials/book_item.html', {'book': book})
    return HttpResponse("")

def delete_book(request, pk):
    Book.objects.filter(id=pk).delete()
    return HttpResponse("")