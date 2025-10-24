from django.shortcuts import render
from django.http import HttpResponse

def download(request, nome, ext):
    arquivo = f"{nome}.{ext}"
    return HttpResponse(f"Baixando: {arquivo}")


# Create your views here.
