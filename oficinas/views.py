from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import InscricaoForm
from .models import Categoria, Inscricao, Oficina, Participante


@login_required
def index(request):
    contexto = {
        "total_categorias": Categoria.objects.count(),
        "total_oficinas": Oficina.objects.count(),
        "total_participantes": Participante.objects.count(),
        "total_inscricoes": Inscricao.objects.count(),
    }
    return render(request, "oficinas/index.html", contexto)


@login_required
def nova_inscricao(request):
    form = InscricaoForm(request.POST or None)
    if form.is_valid():
        inscricao = form.save(commit=False)
        inscricao.funcionario = request.user
        inscricao.save()
        return redirect("oficinas:listagem")
    return render(request, "oficinas/inscricao.html", {"form": form})


@login_required
def listagem(request):
    inscricoes = Inscricao.objects.select_related("participante", "oficina__categoria")
    participante = request.GET.get("participante", "").strip()
    categoria = request.GET.get("categoria", "")
    ano = request.GET.get("ano", "").strip()
    if participante:
        inscricoes = inscricoes.filter(participante__nome__icontains=participante)
    if categoria:
        inscricoes = inscricoes.filter(oficina__categoria_id=categoria)
    if ano.isdigit():
        inscricoes = inscricoes.filter(oficina__data__year=int(ano))
    contexto = {
        "inscricoes": inscricoes,
        "categorias": Categoria.objects.all(),
        "filtro": {"participante": participante, "categoria": categoria, "ano": ano},
    }
    return render(request, "oficinas/listagem_inscricoes.html", contexto)


@login_required
def editar_inscricao(request, pk):
    inscricao = get_object_or_404(Inscricao, pk=pk)
    form = InscricaoForm(request.POST or None, instance=inscricao)
    if form.is_valid():
        form.save()
        return redirect("oficinas:listagem")
    return render(request, "oficinas/inscricao.html", {"form": form, "inscricao": inscricao})


@login_required
@require_POST
def excluir_inscricao(request, pk):
    inscricao = get_object_or_404(Inscricao, pk=pk)
    inscricao.delete()
    return redirect("oficinas:listagem")
