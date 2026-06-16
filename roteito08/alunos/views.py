from django.shortcuts import render

import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Aluno


def pagina_inicial(request):
    return render(request, 'index.html')


@csrf_exempt
def api_alunos(request):

    if request.method == 'GET':
        alunos = Aluno.objects.all()
        dados = [aluno.to_dict() for aluno in alunos]
        return JsonResponse(dados, safe=False)

    elif request.method == 'POST':
        payload = json.loads(request.body)

        nome = payload.get('nome')
        idade = payload.get('idade')
        media = payload.get('media', 8.5)

        if not nome or not isinstance(idade, int):
            return JsonResponse(
                {"erro": "Dados inválidos"},
                status=400
            )

        aluno = Aluno.objects.create(
            nome=nome,
            idade=idade,
            nota=media
        )

        return JsonResponse(
            aluno.to_dict(),
            status=201
        )


@csrf_exempt
def api_alunos_detalhe(request, id):

    if request.method == 'DELETE':

        try:
            aluno = Aluno.objects.get(id=id)
            aluno.delete()

            return JsonResponse({
                "mensagem": "Removido com sucesso"
            })

        except Aluno.DoesNotExist:
            return JsonResponse({
                "erro": "Não encontrado"
            }, status=404)
