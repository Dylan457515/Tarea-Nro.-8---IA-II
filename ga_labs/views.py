import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .algorithms import lab1_ruleta, lab2_torneo, lab3_crossover, lab4_mutacion, lab5_completo

def index(request):
    return render(request, 'ga_labs/index.html')

@csrf_exempt
def api_ruleta(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        n = int(data.get('n', 6))
        g = int(data.get('g', 8))
        resultado = lab1_ruleta.run_lab1_logic(n, g)
        return JsonResponse(resultado)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def api_torneo(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        n = int(data.get('n', 8))
        k = int(data.get('k', 3))
        resultado = lab2_torneo.run_lab2_logic(n, k)
        return JsonResponse(resultado)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def api_crossover(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        g = int(data.get('g', 8))
        resultado = lab3_crossover.run_lab3_logic(g)
        return JsonResponse(resultado)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def api_mutacion(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        g = int(data.get('g', 10))
        p = float(data.get('p', 15))
        resultado = lab4_mutacion.run_lab4_logic(g, p)
        return JsonResponse(resultado)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def api_completo(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        n = int(data.get('n', 10))
        g = int(data.get('g', 30))
        m = float(data.get('m', 5))
        prob_type = data.get('problem_type', 'x2')
        resultado = lab5_completo.run_lab5_logic(n, g, m, prob_type)
        return JsonResponse(resultado)
    return JsonResponse({'error': 'Method not allowed'}, status=405)
