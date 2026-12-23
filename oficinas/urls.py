from django.urls import path

from . import views

app_name = "oficinas"

urlpatterns = [
    path("", views.index, name="index"),
    path("inscricoes/", views.listagem, name="listagem"),
    path("inscricoes/nova/", views.nova_inscricao, name="nova"),
    path("inscricoes/<int:pk>/editar/", views.editar_inscricao, name="editar"),
    path("inscricoes/<int:pk>/excluir/", views.excluir_inscricao, name="excluir"),
]
