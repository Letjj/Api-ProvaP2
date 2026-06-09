from django.urls import path
from .views import lista_conteudos, lista_assistidos

urlpatterns = [
    path('api/catalogo/', lista_conteudos),
    path('api/catalogo/assistidos/', lista_assistidos),
]