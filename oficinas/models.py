from django.conf import settings
from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=60, unique=True)

    def __str__(self):
        return self.nome


class Oficina(models.Model):
    titulo = models.CharField(max_length=120)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="oficinas")
    data = models.DateField()
    local = models.CharField(max_length=80, blank=True)
    vagas = models.PositiveIntegerField(default=20)

    class Meta:
        ordering = ["data", "titulo"]

    def __str__(self):
        return self.titulo


class Participante(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Inscricao(models.Model):
    participante = models.ForeignKey(Participante, on_delete=models.PROTECT, related_name="inscricoes")
    oficina = models.ForeignKey(Oficina, on_delete=models.PROTECT, related_name="inscricoes")
    observacao = models.TextField(blank=True)
    criada_em = models.DateTimeField(auto_now_add=True)
    funcionario = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="inscricoes", null=True, blank=True
    )

    class Meta:
        ordering = ["-criada_em"]
        verbose_name = "inscrição"
        verbose_name_plural = "inscrições"

    def __str__(self):
        return f"{self.participante} em {self.oficina}"
