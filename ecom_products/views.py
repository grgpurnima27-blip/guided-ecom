from django.shortcuts import render

# Create your views here.
# test view


def index(request):

    return render(request, "index.html")
