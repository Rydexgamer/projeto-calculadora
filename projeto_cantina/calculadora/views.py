from django.shortcuts import render

def calcular_imc(request):
    resultado = None
    
    if request.method == 'POST':
        # Captura o que foi digitado no formulário HTML
        peso = float(request.POST.get('peso'))
        altura = float(request.POST.get('altura'))
        
        # Realiza o cálculo lógico
        imc = peso / (altura ** 2)
        resultado = round(imc, 2)
    
    # Retorna a página 'index.html' levando junto o valor do resultado
    return render(request, 'calculadora/index.html', {'resultado': resultado})



def pagina1(x = None):
    return render(x, 'calculadora/index2.html')
def pagina2(x = None):
    return render(x, 'calculadora/index3.html')