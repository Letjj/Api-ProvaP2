from django.http import JsonResponse
from .models import Conteudo

def lista_conteudos(request):
    # Busca todos usando o ORM
    conteudos = Conteudo.objects.all().values()
    # Converte para lista e retorna JSON
    return JsonResponse(list(conteudos), safe=False)

def lista_assistidos(request):
    # Rota filtrada: apenas o que já foi assistido
    assistidos = Conteudo.objects.filter(assistido=True).values()
    return JsonResponse(list(assistidos), safe=False)


