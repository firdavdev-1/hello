from django.shortcuts import render
from .models import *

def index(request):
    context = {
        'kinter':kinter.objects.all(),
        ,
    }
    return render(request, "index.html",context)
