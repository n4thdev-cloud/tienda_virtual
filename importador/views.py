from django.shortcuts import render
from .models import Atomo

def importar_archivo(request):
    if request.method == 'POST' and 'archivo' in request.FILES:
        archivo = request.FILES['archivo']

        for i, linea in enumerate(archivo):
            linea = linea.decode('utf-8').strip()

            # ⛔ Saltar líneas vacías
            if not linea:
                continue

            # ⛔ Saltar encabezado (primera línea)
            if i == 0:
                continue

            try:
                nombre, numero_atomico, electronegatividad, familia = linea.split(';')

                Atomo.objects.create(
                    nombre=nombre,
                    numero_atomico=int(numero_atomico),
                    electronegatividad=float(electronegatividad),
                    familia=familia
                )

            except ValueError:
                # ⛔ Ignora líneas mal formateadas
                continue

        return render(request, 'importador/exito.html')

    return render(request, 'importador/subir.html')


def lista_atomos(request):
    atomos = Atomo.objects.all()
    return render(request, 'importador/lista.html', {'atomos': atomos})