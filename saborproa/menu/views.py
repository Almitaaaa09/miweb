from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')

def desayunos(request):
    return render(request, 'desayunos.html')

def almuerzos(request):
    return render(request, 'almuerzos.html')

def cenas(request):
    return render(request, 'cenas.html')

def plato_del_dia(request):
    return render(request, 'plato_del_dia.html')

