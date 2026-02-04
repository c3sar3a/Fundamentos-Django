from django.shortcuts import render
from django.utils import timezone
from django.http import HttpResponse
# Create your views here.

# def indice(request):
#     return HttpResponse("Hola 😁 Mundo desde 'inicio'")

def indice(request):
    contexto = {
        "ahora": timezone.localtime(),
        "frutas": ["Manzana", "Pera", "Naranja", "Plátano"],
        "modo": "practica",

    }
    #render(peticion, donde, que) 
    # donde es la ubicacio de la plantilla html
    # que son los datos que se enviara a la plantilla y utiliza dentro de la plantilla
    return render(request, "inicio/inicio.html", contexto)

def acerca(request):
    return render(request, "inicio/acerca.html")

def temario(request):
    return render(request, "inicio/temario.html")
    

def pato(request):
    return HttpResponse("Cuac Cuac 🪿")

