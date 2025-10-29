from django.shortcuts import render
from django.http import HttpResponse

def boas_vindas(request):
    return HttpResponse("Bem-Vindo ao meu site Django!")
# Create your views here.
