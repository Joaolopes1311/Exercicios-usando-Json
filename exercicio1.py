"""Exercício 1
Considere que o arquivo “notas.txt” apresenta uma listagem com os dados dos alunos de uma turma.
Cada linha do arquivo apresenta os dados de um aluno, no formato:
RM,NOME,NOTA1,NOTA2,NOTA3,NOTA4
Implemente um programa que leia este arquivo e gere um novo arquivo JSON no formato:
{
 "2101254": {
 "nome": "Benicio Pires",
 "notas": [
 3.6,
 10.0,
 8.5,
 7.0
 ]
 },
 "2101624": {
 "nome": "Bruna Goncalves",
 "notas": [
 9.5,
 8.0,
 6.0,
 5.5
 ]
 }
}
"""

import json

with open('notas.txt', 'r', encoding='utf-8') as arquivo:  # abre o arquivo txt

    alunos = {}  # dicionario vazio
    for linha in arquivo:  # percorre linhas do arquivo
        dados = linha.split(',')  # separa os campos da linha
        rm = dados[0]
        nome = dados[1]
        notas = [float(dados[2]), float(dados[3]), float(dados[4]), float(dados[5])]

        alunos[rm] = {'nome': nome,
                      'notas': notas}  # insere dados no dicionario

with open('notas.json', 'w', encoding='utf-8') as arquivo:  # cria o arquivo json
    json.dump(alunos, arquivo, indent=4, ensure_ascii=False)

