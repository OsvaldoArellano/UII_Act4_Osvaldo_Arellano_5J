from django.shortcuts import render

# Create your views here.
def index(request):
        vehiculos = [
        {
            'marca': 'Toyota',
            'modelo': 'Corolla',
            'año': 2022
        },
        {
            'marca': 'Honda',
            'modelo': 'Civic',
            'año': 2023
        },
        {
            'marca': 'Ford',
            'modelo': 'Mustang',
            'año': 2021
        }
        ]
        contexto = {'vehiculos': vehiculos}
        return render(request, 'index.html', contexto)