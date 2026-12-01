from django.test import TestCase
from django.template import loader
from .models import Book

def testing(request):
    mydata = Book.objects.all()
    template = loader.get_template('template.html')
    context = {
        'mybooks': mydata,
    }
    return HttpResponse(template.render(context, request))


# Create your tests here.
