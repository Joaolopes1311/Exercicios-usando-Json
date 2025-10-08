"""Exercício 2
Considere o arquivo “foods.txt”, com três colunas, no formato abaixo, onde cada linha representa um
indivíduo com suas respectivas informações.
NAME,ID,FAVORITEFOOD
Implemente um programa que a partir do arquivo indicado gere um arquivo JSON no formato:
{
 "1": {
 "name": "John Doe",
 "food": "pizza"
 },
 "2": {
 "name": "Jane Smith",
 "food": "sushi"
 },
 "3": {
 "name": "Michael Johnson",
 "food": "steak"
 }
}"""

import json

with open('foods.txt', 'r', encoding='utf-8') as arquivo:       # abre arquivo txt

    dicionario = {}
    for linha in arquivo:                                       # percorre linhas do arquivo
        lista = linha.split(',')                                # separa campos da linha
        nome = lista[0]
        id = lista[1]
        prato = lista[2].replace('\n', '')

        dicionario[id] = {'nome': nome,
                          'food': prato}                        # insere no dicionario

with open('foods.json', 'w', encoding='utf-8') as arquivo:      # cria arquivo json
    json.dump(dicionario, arquivo, indent=4, ensure_ascii=False)