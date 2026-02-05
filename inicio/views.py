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

def perfil_estudiante(request):
    # DICCIONARIO DE DATOS
    datos = {
        "nombre": "César Quispe",
        "titulo": "Ingeniero Mecánico y de Software",
        "edad": 35,
        "habilidades": ["Python 😬", "Django 😬", "Electrónica 👍", "Energías Renovables 👍", "Gestión de Proyectos 🙌"],
        "activo": True,
    }
    
    
    return render(request, "inicio/perfil.html", datos)