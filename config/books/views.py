from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    books = [
        {"title": "Wuthering Heights", "Author": "Emily Bronte", "Available": True}
        {"title": "Wuthering Heights 2", "Author": "Emily Bronter", "Available": False}
        {"title": "Wuthering Heights 3", "Author": "Emily Brontea", "Available": True}
        {"title": "Wuthering Heights 4", "Author": "Emily Brontez", "Available": False}
    ]
    context = {
        "page_title": "Raamatute_Nimekiri",
        "books" books,
    }
    return render(request, 'books/index.html', context)

def about(request):
    return render(request, 'books/about.html')

# Create your views here.
