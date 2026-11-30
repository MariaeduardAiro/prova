import csv
import math

# VERSAO 1: sistema de produtos e vendas.
# Mantem as mesmas opcoes, dados e arquivos do programa original.

# Formata o nome e o preco para exibir na tela.
def formatar_item(nome, preco, quantidade):
    return f"{nome}.......... R$ {preco:.2f} | Estoque: {quantidade}"

# Procura um produto pelo nome, sem diferenciar maiusculas/minusculas.
def procurar_item(produtos, nome):
    nome = nome.strip().casefold()
    for item in produtos:
        if item[0].casefold() == nome:
            return item
    return None

# Converte o preco e verifica se e um numero permitido.
def ler_quantidade(mensagem):
    """Solicita uma quantidade inteira igual ou maior que zero."""
    try:
        quantidade = int(input(mensagem))
        if quantidade < 0:
            raise ValueError
        return quantidade
    except ValueError:
        print("Quantidade invalida. Digite um numero inteiro igual ou maior que zero.")
        return None

# Valida o preco informado pelo usuario.
def validar_valor(texto):
    try:
        valor = float(texto)
    except ValueError:
        return None
    if not math.isfinite(valor) or valor < 0:
        return None
    return valor

# Exibe as dez opcoes do programa.
def exibir_menu():
    print("\n---------- MENU ----------")
    print("1 - Cadastrar produto")
    print("2 - Consultar produto")
    print("3 - Listar produtos cadastrados")
    print("4 - Remover produto")
    print("5 - Consultar desempenho de vendas")
    print("6 - Ranking de produtos")
    print("7 - Alterar produto")
    print("8 - Registrar venda")
    print("9 - Cancelar venda")
    print("10 - Sair")

# Salva a lista completa no arquivo de produtos.
def salvar_produtos(produtos):
    with open("produtos.csv", "w", newline="", encoding="utf-8") as arquivo:
        csv.writer(arquivo).writerows(produtos)

# Le o arquivo de produtos. Se ele nao existir, devolve None.
def carregar_produtos():
    try:
        with open("produtos.csv", "r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo)
            return [(linha[0], float(linha[1]), int(linha[2]) if len(linha) > 2 else 0) for linha in leitor if linha]
    except FileNotFoundError:
        return None

# Inclui um produto novo depois de conferir nome e preco.
def cadastrar_produto(produtos):
    nome = input("Nome do produto: ").strip()
    if not nome:
        print("O nome do produto nao pode ficar vazio.")
        return
    if procurar_item(produtos, nome) is not None:
        print("Ja existe um produto cadastrado com esse nome.")
        return

    preco = None
    while preco is None or preco <= 0:
        preco = validar_valor(input("Preco do produto (maior que zero): "))
        if preco is None or preco <= 0:
            print("Preco invalido. Digite um valor maior que zero.")

    quantidade = ler_quantidade("Quantidade inicial em estoque: ")
    if quantidade is None:
        return

    # O produto entra no inicio da lista, como no programa original.
    produtos.insert(0, (nome, preco, quantidade))
    salvar_produtos(produtos)
    print("Produto cadastrado com sucesso!")
    print(f"Total de produtos: {len(produtos)}")

# Localiza e apresenta um produto.
def consultar_produto(produtos):
    nome = input("Digite o nome do produto: ")
    item = procurar_item(produtos, nome)
    if item is None:
        print("Produto nao encontrado.")
        return
    print("Produto encontrado:", formatar_item(item[0], item[1], item[2]))

# Apaga da lista o produto selecionado.
def remover_produto(produtos):
    nome = input("Digite o nome do produto que deseja remover: ").strip()
    item = procurar_item(produtos, nome)
    if item is None:
        print("Produto nao encontrado.")
        return
    produtos.remove(item)
    salvar_produtos(produtos)
    print(f"Produto '{item[0]}' removido.")

# Altera nome e preco de um produto ja cadastrado.
def alterar_produto(produtos):
    nome = input("Digite o nome do produto que deseja alterar: ").strip()
    antigo = procurar_item(produtos, nome)
    if antigo is None:
        print("Produto nao encontrado.")
        return

    novo_nome = input("Novo nome (Enter para manter o atual): ").strip()
    if novo_nome == "":
        novo_nome = antigo[0]

    repetido = procurar_item(produtos, novo_nome)
    if repetido is not None and repetido != antigo:
        print("Ja existe outro produto com esse nome.")
        return

    novo_preco = validar_valor(input("Novo preco: "))
    if novo_preco is None:
        print("Preco invalido. Digite um valor igual ou maior que zero.")
        return

    indice = produtos.index(antigo)
    nova_quantidade = ler_quantidade("Nova quantidade em estoque: ")
    if nova_quantidade is None:
        return

    produtos[indice] = (novo_nome, novo_preco, nova_quantidade)
    salvar_produtos(produtos)
    print("Produto alterado com sucesso!")

# Ordena alfabeticamente e mostra todos os produtos.
def listar_produtos(produtos):
    print("-------------- Produtos Cadastrados --------------")
    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    produtos.sort(key=lambda item: item[0].casefold())
    for numero, item in enumerate(produtos, start=1):
        print(f"{numero}. {formatar_item(item[0], item[1], item[2])}")
    print(f"Total de produtos: {len(produtos)}")

# Historico inicial usado quando o arquivo de vendas ainda nao existe.
vendas = [
    ["Caderno", 10, "2026-01-15"], ["Caderno", 12, "2026-02-10"],
    ["Caderno", 8, "2026-03-05"], ["Caderno", 14, "2026-04-05"],
    ["Caderno", 16, "2026-05-01"], ["Caderno", 18, "2026-06-15"],
    ["Caderno", 20, "2026-07-10"], ["Caneta", 40, "2026-02-20"],
    ["Caneta", 30, "2026-03-10"], ["Caneta", 20, "2026-04-05"],
    ["Caneta", 10, "2026-05-01"], ["Caneta", 5, "2026-06-15"],
    ["Caneta", 15, "2026-07-10"], ["Mochila", 35, "2026-02-05"],
    ["Mochila", 42, "2026-03-12"], ["Mochila", 38, "2026-04-18"],
    ["Mochila", 45, "2026-05-20"], ["Borracha", 3, "2026-02-08"],
    ["Borracha", 5, "2026-03-15"], ["Borracha", 4, "2026-04-10"],
    ["Borracha", 6, "2026-05-14"]
]

# Grava as vendas no arquivo CSV.
def salvar_vendas(vendas):
    with open("vendas.csv", "w", newline="", encoding="utf-8") as arquivo:
        csv.writer(arquivo).writerows(vendas)

# Recupera as vendas do arquivo e converte a quantidade para inteiro.
def carregar_vendas():
    try:
        with open("vendas.csv", "r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo)
            return [[linha[0], int(linha[1]), linha[2]] for linha in leitor if linha]
    except FileNotFoundError:
        return None

# Registra uma venda de um produto existente.
def registrar_venda(produtos, vendas):
    nome = input("Digite o nome do produto: ").strip()
    item = procurar_item(produtos, nome)
    if item is None:
        print("Produto nao encontrado no catalogo.")
        return

    try:
        quantidade = int(input("Digite a quantidade vendida: "))
    except ValueError:
        print("Quantidade invalida. Digite um numero inteiro positivo.")
        return
    if quantidade <= 0:
        print("Quantidade invalida. Digite um numero inteiro positivo.")
        return

    if quantidade > item[2]:
        print(f"Estoque insuficiente. Disponivel: {item[2]} unidade(s).")
        return

    data = input("Digite a data da venda: ").strip()
    vendas.append([item[0], quantidade, data])
    indice = produtos.index(item)
    produtos[indice] = (item[0], item[1], item[2] - quantidade)
    salvar_produtos(produtos)
    salvar_vendas(vendas)
    print("Venda registrada com sucesso!")

# Lista as vendas e permite escolher qual sera cancelada.
def cancelar_venda(produtos, vendas):
    if not vendas:
        print("Nao ha vendas para cancelar.")
        return

    print("---------- Vendas registradas ----------")
    for numero, venda in enumerate(vendas, start=1):
        print(f"{numero}. {venda[0]} - {venda[1]} - {venda[2]}")

    try:
        escolha = int(input("Digite o numero da venda que deseja cancelar: "))
    except ValueError:
        print("Numero invalido.")
        return
    if escolha < 1 or escolha > len(vendas):
        print("Numero invalido.")
        return

    apagada = vendas.pop(escolha - 1)
    item = procurar_item(produtos, apagada[0])
    if item is not None:
        indice = produtos.index(item)
        produtos[indice] = (item[0], item[1], item[2] + apagada[1])
        salvar_produtos(produtos)
    salvar_vendas(vendas)
    print(f"Venda de '{apagada[0]}' cancelada.")

# Calcula a media das quantidades vendidas de um produto.
def calcular_media(vendas, nome):
    quantidades = []
    for venda in vendas:
        if venda[0].casefold() == nome.strip().casefold():
            quantidades.append(venda[1])
    if len(quantidades) == 0:
        return None
    return sum(quantidades) / len(quantidades)

# Classifica a media em alto, medio, baixo ou sem historico.
def classificar(media):
    if media is None:
        return "Sem historico"
    elif media >= 30:
        return "Alto"
    elif media >= 10:
        return "Medio"
    return "Baixo"

# Mostra o desempenho do produto informado.
def consultar_desempenho(vendas):
    nome = input("Digite o nome do produto: ").strip()
    media = calcular_media(vendas, nome)
    print("Produto:", nome)
    if media is None:
        print("Media de vendas: sem historico")
    else:
        print("Media de vendas:", media)
    print("Desempenho:", classificar(media))

# Calcula as medias, ordena o ranking e salva o resultado em texto.
def ranking_produtos(vendas):
    resultados = []
    nomes = []

    for venda in vendas:
        nome = venda[0]
        if nome not in nomes:
            media = calcular_media(vendas, nome)
            resultados.append([nome, media, classificar(media)])
            nomes.append(nome)

    if not resultados:
        print("Nenhuma venda cadastrada.")
        return

    resultados.sort(key=lambda registro: registro[1], reverse=True)
    print("---------- Ranking de desempenho ----------")
    with open("ranking.txt", "w", encoding="utf-8") as arquivo:
        for numero, registro in enumerate(resultados, start=1):
            print(f"{numero}. {registro[0]} - {registro[1]:.1f} - {registro[2]}")
            arquivo.write(f"{numero};{registro[0]};{registro[1]:.1f};{registro[2]}\\n")
    print("Ranking salvo em ranking.txt")

# Recupera os dados existentes ou cria os arquivos pela primeira vez.
produtos = carregar_produtos()
if produtos is None:
    produtos = []
    salvar_produtos(produtos)

vendas_carregadas = carregar_vendas()
if vendas_carregadas is None:
    salvar_vendas(vendas)
else:
    vendas = vendas_carregadas

# O ciclo continua ate a escolha de sair.
rodando = True
while rodando:
    exibir_menu()
    opcao = input("Digite um numero: ").strip()

    if opcao == "1":
        cadastrar_produto(produtos)
    elif opcao == "2":
        consultar_produto(produtos)
    elif opcao == "3":
        listar_produtos(produtos)
    elif opcao == "4":
        remover_produto(produtos)
    elif opcao == "5":
        consultar_desempenho(vendas)
    elif opcao == "6":
        ranking_produtos(vendas)
    elif opcao == "7":
        alterar_produto(produtos)
    elif opcao == "8":
        registrar_venda(produtos, vendas)
    elif opcao == "9":
        cancelar_venda(produtos, vendas)
    elif opcao == "10":
        rodando = False
    else:
        print("Opcao invalida.")