from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_manutencoes, name='lista'),
    path('cadastrar/', views.cadastrar_manutencao, name='cadastrar'),
    path('detalhe/<int:id>/', views.detalhe_manutencao, name='detalhe'),

    path('login/', views.login_usuario, name='login'),
    path('cadastro/', views.cadastro_usuario, name='cadastro_usuario'),
    path('logout/', views.logout_usuario, name='logout'),
    path('excluir/<int:id>/', views.excluir_manutencao, name='excluir'),
]

