from django.shortcuts import render
from .models import Book

def home(request): return render(request, 'index.html')

def books(request):
    return render(request, 'books.html', {'books': Book.objects.all()})

def authors(request):
    data = {'authors': ['R.K. Narayan', 'Chetan Bhagat']}
    return render(request, 'authors.html', data)

def borrowed(request): return render(request, 'borrowed.html')
