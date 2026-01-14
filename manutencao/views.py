from django.shortcuts import render, redirect
from .models import Manutencao
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required


def lista_manutencoes(request):
    manutencoes = Manutencao.objects.all()
    return render(request, 'manutencao/lista.html', {'manutencoes': manutencoes})


def cadastrar_manutencao(request):
    if request.method == 'POST':
        local = request.POST['local']
        descricao = request.POST['descricao']
        status = request.POST['status']
        data = request.POST['data']

        manutencao = Manutencao(
            local=local,
            descricao=descricao,
            status=status,
            data=data
        )
        manutencao.save()
        return redirect('lista')

    return render(request, 'manutencao/cadastro.html')


def detalhe_manutencao(request, id):
    manutencao = Manutencao.objects.get(id=id)
    return render(request, 'manutencao/detalhe.html', {'manutencao': manutencao})

def cadastro_usuario(request):
    if request.method == 'POST':
        username = request.POST['username']
        senha = request.POST['senha']

        User.objects.create_user(username=username, password=senha)
        return redirect('login')

    return render(request, 'cadastro_usuario.html')

def login_usuario(request):
    mensagem = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        senha = request.POST.get('senha')

        if username == '' or senha == '':
            mensagem = 'Preencha usuário e senha'
        else:
            user = authenticate(request, username=username, password=senha)

            if user is not None:
                login(request, user)
                return redirect('lista')
            else:
                mensagem = 'Usuário ou senha inválidos'

    return render(request, 'login.html', {'mensagem': mensagem})


def logout_usuario(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def lista_manutencoes(request):
    manutencoes = Manutencao.objects.all()
    return render(request, 'manutencao/lista.html', {'manutencoes': manutencoes})

def excluir_manutencao(request, id):
    manutencao = Manutencao.objects.get(id=id)
    manutencao.delete()
    return redirect('lista')



