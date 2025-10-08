"""Exercício 3
Considere o arquivo “heroes.json”, com informações sobre 10 super-heróis. Faça um programa em Python
que leia o arquivo json e informe os nomes dos heróis que possuem o poder de voar ("Flight")"""

import json
# abre o arquivo para leitura
with open('heroes.json', 'r', encoding='utf-8') as file:
    # carrega dicionário do arquio json
    dicionario = json.load(file)

# gera lista com heróis da equipe
lista_herois = dicionario['members']

# percorre lista de heróis
for heroi in lista_herois:

    # gera lista de poderes do herói
    lista_poderes = heroi['powers']

    # verifica se tem o poder 'Flight'
    if 'Flight' in lista_poderes:
        print(f'Nome: {heroi['name']}')
        print(f'Poderes: {lista_poderes}')
        print('-'*40)