"""Exercício 4
Implemente um sistema para cadastro de Pets, com as opções Inserir, Excluir, Listar Todos.
Utilize um arquivo JSON para armazenar as informações.
O arquivo JSON deve ter a estrutura abaixo e conforme as operações realizadas, o arquivo deve ser
modificado.
[
 {
 "tipo": "Cachorro",
 "nome": "Bebel",
 "idade": 4
 },
 {
 "tipo": "Hamster",
 "nome": "Pimpão",
 "idade": 2
 },
 {
 "tipo": "Cavalo",
 "nome": "Trovão",
 "idade": 6
 }
]"""

import os
import json


def listar() -> None:
    """Listar os dados dos Pets Cadastrados"""
    try:
        if os.path.exists('pets.json'):  # verifica se arquivo existe
            with open('pets.json', 'r', encoding='utf-8') as arquivo:  # abre arquivo json
                pets = json.load(arquivo)  # carrega dados do arquivo
                if len(pets) > 0:  # se houver itens na lista
                    for item in pets:  # percorre os itens da lista
                        print('-' * 40)
                        print(f"Nome: {item['nome']}")  # exibe informações
                        print(f"Tipo: {item['tipo']}")
                        print(f"Idade: {item['idade']}")
                else:
                    print('Não há pets cadastrados')
        else:
            print('Não há pets cadastrados')
    except FileNotFoundError:
        print('ERRO: Não foi possível abrir o arquivo')


def inserir() -> None:
    """Cadastrar um novo Pet"""
    try:
        if os.path.exists('pets.json'):  # verifica se arquivo existe
            with open('pets.json', 'r', encoding='utf-8') as arquivo:  # abre o arquivo json
                lista = json.load(arquivo)  # gera lista com os dados lidos
        else:
            lista = []  # gera lista vazia

        nome = input('Nome: ')  # solicita dados ao usuário
        tipo = input('Tipo: ')
        idade = int(input('Idade: '))
        pet = {'tipo': tipo,
               'nome': nome,
               'idade': idade}  # cria um dicionario
        lista.append(pet)  # insere dicionario na lista

        with open('pets.json', 'w', encoding='utf-8') as arquivo:  # gera arquivo json
            json.dump(lista, arquivo, indent=4, ensure_ascii=False)

    except FileNotFoundError:
        print('ERRO. O arquivo não pode ser aberto.')
    except ValueError:
        print('ERRO. O valor informado para a idade deve ser inteiro')


def excluir() -> None:
    """Excluir um Pet"""
    try:
        if os.path.exists('pets.json'):  # verifica se arquivo existe
            pets = []
            with open('pets.json', 'r', encoding='utf-8') as arquivo:  # abre o arquivo json
                pets = json.load(arquivo)  # carrega dados para uma lista
            if len(pets) > 0:
                nome = input('Informe o nome do animal que será excluído: ')
                achou = False
                for item in pets:  # busca pet na lista
                    if item['nome'] == nome:
                        pets.remove(item)  # remove o pet
                        print('Pet excluído com sucesso')
                        achou = True
                        break
                if achou is True:  # atualiza o arquivo
                    with open('pets.json', 'w', encoding='utf-8') as arquivo:
                        json.dump(pets, arquivo, indent=4, ensure_ascii=False)
                else:
                    print('Este Pet não está cadastrado')
            else:
                print('Não há pets cadastrados')
        else:
            print('Não há pets cadastrados')
    except FileExistsError:
        print('ERRO: Não foi possível abrir o arquivo.')


def menu() -> None:
    """Exibe menu principal do sistema"""
    while True:
        try:
            print('\n1 - Inserir')
            print('2 - Excluir')
            print('3 - Listar')
            print('4 - Sair')
            opcao = int(input('Escolha a Opção: '))
            match opcao:
                case 1:
                    inserir()
                case 2:
                    excluir()
                case 3:
                    listar()
                case 4:
                    break
                case _:
                    print('Opção inválida')
        except ValueError:
            print('Digite um numero inteiro')


menu()

