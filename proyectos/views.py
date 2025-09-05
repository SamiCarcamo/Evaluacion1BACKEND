from django.shortcuts import render


def inicio(request):
    return render(request, 'proyectos/inicio.html')

def lista_proyectos(request):
    proyectos = [
        {'nombre': 'Proyecto 1', 'descripcion': 'Descripción del Proyecto 1.'},
        {'nombre': 'Proyecto 2', 'descripcion': 'Descripción del Proyecto 2.'},
        {'nombre': 'Proyecto 3', 'descripcion': 'Descripción del Proyecto 3.'},
    ]
    contexto = {
        'proyectos': proyectos,
    }
    return render(request, 'proyectos/lista_proyectos.html', contexto)