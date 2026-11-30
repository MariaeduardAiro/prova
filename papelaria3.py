import csv
import math

# VERSAO 2: mesmas funcionalidades, mas com outra organizacao.
# O menu utiliza um dicionario para chamar cada operacao.

# Devolve uma linha pronta para mostrar o produto e seu preco.
def mostrar_item(nome, preco, quantidade):
    texto = f"{nome}.......... R$ {preco:.2f} | Estoque: {quantidade}"
    return texto

# Pesquisa pelo nome do produto.
def buscar(lista, texto):
    chave = texto.strip().casefold()
    for registro in lista:
        if registro[0].casefold() == chave:
            return registro
    return None

# Verifica se o texto informado representa um preco valido.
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

# Confere se o preco digitado e valido.
def ler_preco(texto):
    try:
        numero = float(texto)
    except ValueError:
        return None
    if not math.isfinite(numero) or numero < 0:
        return None
    return numero

# Apresenta as opcoes em uma lista numerada.
def mostrar_menu():
    nomes_opcoes = [
        "Cadastrar produto", "Consultar produto",
        "Listar produtos cadastrados", "Remover produto",
        "Consultar desempenho de vendas", "Ranking de produtos",
        "Alterar produto", "Registrar venda", "Cancelar venda", "Sair"
    ]
    print("\n========== MENU ==========")
    for numero, nome in enumerate(nomes_opcoes, start=1):
        print(f"{numero} - {nome}")

# Salva o catalogo no arquivo produtos.csv.
def escrever_catalogo(lista):
    with open("produtos.csv", "w", newline="", encoding="utf-8") as arquivo:
        gravador = csv.writer(arquivo)
        gravador.writerows(lista)

# Carrega os produtos do CSV. None significa que o arquivo nao existe.
def ler_catalogo():
    try:
        with open("produtos.csv", "r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo)
            catalogo = []
            for linha in leitor:
                if linha:
                    catalogo.append((linha[0], float(linha[1]), int(linha[2]) if len(linha) > 2 else 0))
            return catalogo
    except FileNotFoundError:
        return None

# Cadastra um novo produto no catalogo.
def adicionar(catalogo):
    nome = input("Nome do produto: ").strip()
    if nome == "":
        print("O nome do produto nao pode ficar vazio.")
        return
    if buscar(catalogo, nome) is not None:
        print("Ja existe um produto cadastrado com esse nome.")
        return

    preco = None
    while preco is None or preco <= 0:
        preco = ler_preco(input("Preco do produto (maior que zero): "))
        if preco is None or preco <= 0:
            print("Preco invalido. Digite um valor maior que zero.")

    quantidade = ler_quantidade("Quantidade inicial em estoque: ")
    if quantidade is None:
        return

    # O novo produto e colocado na primeira posicao da lista.
    catalogo.insert(0, (nome, preco, quantidade))
    escrever_catalogo(catalogo)
    print("Produto cadastrado com sucesso!")
    print("Total de produtos:", len(catalogo))

# Mostra os dados de um produto encontrado pelo nome.
def pesquisar(catalogo):
    nome = input("Digite o nome do produto: ")
    resultado = buscar(catalogo, nome)
    if resultado is None:
        print("Produto nao encontrado.")
    else:
        print("Produto encontrado:", mostrar_item(resultado[0], resultado[1], resultado[2]))

# Remove um registro do catalogo.
def apagar(catalogo):
    nome = input("Digite o nome do produto que deseja remover: ").strip()
    resultado = buscar(catalogo, nome)
    if resultado is None:
        print("Produto nao encontrado.")
        return
    catalogo.remove(resultado)
    escrever_catalogo(catalogo)
    print(f"Produto '{resultado[0]}' removido.")

# Faz a alteracao do nome e/ou do preco de um item.
def atualizar(catalogo):
    nome = input("Digite o nome do produto que deseja alterar: ").strip()
    anterior = buscar(catalogo, nome)
    if anterior is None:
        print("Produto nao encontrado.")
        return

    nome_novo = input("Novo nome (Enter para manter o atual): ").strip()
    if not nome_novo:
        nome_novo = anterior[0]

    duplicado = buscar(catalogo, nome_novo)
    if duplicado is not None and duplicado != anterior:
        print("Ja existe outro produto com esse nome.")
        return

    preco_novo = ler_preco(input("Novo preco: "))
    if preco_novo is None:
        print("Preco invalido. Digite um valor igual ou maior que zero.")
        return

    # Substitui o registro na mesma posicao em que estava.
    indice = catalogo.index(anterior)
    quantidade_nova = ler_quantidade("Nova quantidade em estoque: ")
    if quantidade_nova is None:
        return

    catalogo[indice] = (nome_novo, preco_novo, quantidade_nova)
    escrever_catalogo(catalogo)
    print("Produto alterado com sucesso!")

# Ordena e imprime o catalogo.
def exibir_catalogo(catalogo):
    print("-------------- Produtos Cadastrados --------------")
    if len(catalogo) == 0:
        print("Nenhum produto cadastrado.")
        return

    catalogo.sort(key=lambda produto: produto[0].casefold())
    for numero, produto in enumerate(catalogo, 1):
        print(f"{numero}. {mostrar_item(produto[0], produto[1], produto[2])}")
    print("Total de produtos:", len(catalogo))

# Vendas de exemplo, usadas na primeira execucao do programa.
historico = [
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

# Registra as vendas no arquivo vendas.csv.
def escrever_vendas(lista):
    with open("vendas.csv", "w", newline="", encoding="utf-8") as arquivo:
        csv.writer(arquivo).writerows(lista)

# Le as vendas e converte a quantidade para inteiro.
def ler_vendas():
    try:
        with open("vendas.csv", "r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo)
            return [[linha[0], int(linha[1]), linha[2]] for linha in leitor if linha]
    except FileNotFoundError:
        return None

# Registra uma nova venda depois de conferir produto e quantidade.
def adicionar_venda(catalogo, vendas):
    nome = input("Digite o nome do produto: ").strip()
    produto = buscar(catalogo, nome)
    if produto is None:
        print("Produto nao encontrado no catalogo.")
        return

    try:
        qtd = int(input("Digite a quantidade vendida: "))
    except ValueError:
        print("Quantidade invalida. Digite um numero inteiro positivo.")
        return
    if qtd <= 0:
        print("Quantidade invalida. Digite um numero inteiro positivo.")
        return

    if qtd > produto[2]:
        print(f"Estoque insuficiente. Disponivel: {produto[2]} unidade(s).")
        return

    data = input("Digite a data da venda: ").strip()
    vendas.append([produto[0], qtd, data])
    posicao = catalogo.index(produto)
    catalogo[posicao] = (produto[0], produto[1], produto[2] - qtd)
    escrever_catalogo(catalogo)
    escrever_vendas(vendas)
    print("Venda registrada com sucesso!")

# Mostra o historico e apaga a venda escolhida pelo numero.
def retirar_venda(catalogo, vendas):
    if len(vendas) == 0:
        print("Nao ha vendas para cancelar.")
        return

    print("---------- Vendas registradas ----------")
    for indice, venda in enumerate(vendas, start=1):
        print(f"{indice}. {venda[0]} - {venda[1]} - {venda[2]}")

    try:
        numero = int(input("Digite o numero da venda que deseja cancelar: "))
    except ValueError:
        print("Numero invalido.")
        return
    if numero not in range(1, len(vendas) + 1):
        print("Numero invalido.")
        return

    cancelada = vendas.pop(numero - 1)
    produto = buscar(catalogo, cancelada[0])
    if produto is not None:
        posicao = catalogo.index(produto)
        catalogo[posicao] = (produto[0], produto[1], produto[2] + cancelada[1])
        escrever_catalogo(catalogo)
    escrever_vendas(vendas)
    print(f"Venda de '{cancelada[0]}' cancelada.")

# Retorna a media de vendas de um produto ou None se nao houver registros.
def media_vendida(vendas, nome):
    lista_quantidades = [
        venda[1] for venda in vendas
        if venda[0].casefold() == nome.strip().casefold()
    ]
    if not lista_quantidades:
        return None
    return sum(lista_quantidades) / len(lista_quantidades)

# Define o texto de desempenho com base na media.
def definir_desempenho(media):
    if media is None:
        return "Sem historico"
    if media >= 30:
        return "Alto"
    if media >= 10:
        return "Medio"
    return "Baixo"

# Consulta a media e a classificacao de um produto.
def analisar_vendas(vendas):
    nome = input("Digite o nome do produto: ").strip()
    media = media_vendida(vendas, nome)
    print("Produto:", nome)
    if media is None:
        print("Media de vendas: sem historico")
    else:
        print("Media de vendas:", media)
    print("Desempenho:", definir_desempenho(media))

# Cria o ranking, mostra na tela e salva em ranking.txt.
def classificar_produtos(vendas):
    nomes = []
    for venda in vendas:
        if venda[0] not in nomes:
            nomes.append(venda[0])

    if not nomes:
        print("Nenhuma venda cadastrada.")
        return

    tabela = []
    for nome in nomes:
        media = media_vendida(vendas, nome)
        tabela.append([nome, media, definir_desempenho(media)])

    tabela.sort(key=lambda linha: linha[1], reverse=True)
    print("---------- Ranking de desempenho ----------")
    with open("ranking.txt", "w", encoding="utf-8") as arquivo:
        for posicao, linha in enumerate(tabela, start=1):
            print(f"{posicao}. {linha[0]} - {linha[1]:.1f} - {linha[2]}")
            arquivo.write(f"{posicao};{linha[0]};{linha[1]:.1f};{linha[2]}\\n")
    print("Ranking salvo em ranking.txt")

# Carrega o catalogo salvo anteriormente.
produtos = ler_catalogo()
if produtos is None:
    produtos = []
    escrever_catalogo(produtos)

# Carrega vendas anteriores ou cria o arquivo com os dados de exemplo.
vendas_anteriores = ler_vendas()
if vendas_anteriores is None:
    escrever_vendas(historico)
else:
    historico = vendas_anteriores

# Dicionario que relaciona cada numero do menu a uma funcao.
# As funcoes lambda permitem passar os dados necessarios para cada operacao.
comandos = {
    "1": lambda: adicionar(produtos),
    "2": lambda: pesquisar(produtos),
    "3": lambda: exibir_catalogo(produtos),
    "4": lambda: apagar(produtos),
    "5": lambda: analisar_vendas(historico),
    "6": lambda: classificar_produtos(historico),
    "7": lambda: atualizar(produtos),
    "8": lambda: adicionar_venda(produtos, historico),
    "9": lambda: retirar_venda(produtos, historico)
}

ativo = True
while ativo:
    mostrar_menu()
    escolha = input("Digite um numero: ").strip()

    if escolha == "10":
        ativo = False
    elif escolha in comandos:
        comandos[escolha]()  # Executa a funcao correspondente a opcao.
    else:
        print("Opcao invalida.")