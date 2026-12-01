from django.http import HttpResponse
from django.shortcuts import render
from django.template import loader
from .models import Book

def index(request):
    books = Book.objects.all()
    context = {
        "page_title": "Raamatute_Nimekiri",
        "books": books,
    }
    return render(request, 'books/index.html', context)

def about(request):
    return render(request, 'books/about.html')

def testing(request):
    mydata = Book.objects.filter(author="Emily Bronte").values()
    template = loader.get_template('template.html')
    context = {
        'mybooks': mydata,
    }
    return HttpResponse(template.render(context, request))

def available(request):
    available = Book.objects.filter(available=True)
    context = {
        "page_title": "Available Books",
        "available": available,
    }
    return render(request, 'books/available.html', context)


# Create your views here.
