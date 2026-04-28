from django.shortcuts import render

def ContarLetras(texto):
    TextoSemEspaco = "".join(texto.split())
    return len(TextoSemEspaco)

def home(request):
    resultado = None
    texto = ""

    if request.method == "POST":
        texto = request.POST.get("texto", "")
        resultado = ContarLetras(texto)

    return render(request, "contletras/home.html", {
        "resultado": resultado,
        "texto": texto
    })