from django.db import models

class Conteudo(models.Model):
    TIPOS_CHOICES = [
        ('FILME', 'Filme'),
        ('SERIE', 'Série'),
    ]

    titulo = models.CharField(max_length=150)
    ano_lancamento = models.IntegerField()
    genero = models.CharField(max_length=50)
    tipo = models.CharField(max_length=10, choices=TIPOS_CHOICES, default='FILME')
    assistido = models.BooleanField(default=False)
    sinopse = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.titulo
