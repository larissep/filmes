from django.urls import path
from .views import FilmeListView, FilmeDetailView, FilmeCreateView, FilmeUpdateView, FilmeDeleteView

urlpatterns = [
    path('', FilmeListView.as_view(), name='listar'),
    path('filme/<int:pk>/', FilmeDetailView.as_view(), name='detalhe'),
    path('novo/', FilmeCreateView.as_view(), name='novo'),
    path('editar/<int:pk>/', FilmeUpdateView.as_view(), name='editar'),
    path('deletar/<int:pk>/', FilmeDeleteView.as_view(), name='deletar'),
]
