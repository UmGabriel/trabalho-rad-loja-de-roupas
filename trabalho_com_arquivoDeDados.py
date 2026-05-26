# =============================================================================
#  LOJA DE ROUPAS — CRUD COM ARQUIVO DE DADOS 
#  Disciplina: Desenvolvimento Rápido de Aplicações em Python
#  Professor: Lázaro Pereira de Oliveira
# =============================================================================

import os

ARQ_CLIENTES     = "clientes.txt"
ARQ_FORNECEDORES = "fornecedores.txt"
ARQ_PRODUTOS     = "produtos.txt"
ARQ_VENDAS       = "vendas.txt"
ARQ_COMPRAS      = "compras.txt"


# =============================================================================
#  UTILITÁRIOS GERAIS
# =============================================================================

def separador(char="=", largura=60):
    print(char * largura)


def pausar():
    input("\n  Pressione ENTER para continuar...")


# =============================================================================
#          CAMADA DE ARQUIVO — funções de leitura e escrita
# =============================================================================

def garantir_arquivo(arquivo, cabecalho):
    """Cria o arquivo com cabeçalho se ainda não existir."""
    if not os.path.exists(arquivo):
        with open(arquivo, "w", encoding="utf-8") as arq:
            arq.write(cabecalho + "\n")


def ler_linhas(arquivo):
    """Lê todas as linhas do arquivo (sem o cabeçalho) e retorna uma lista."""
    try:
        with open(arquivo, "r", encoding="utf-8") as arq:
            linhas = arq.readlines()
        return [linha.strip() for linha in linhas[1:] if linha.strip()]
    except FileNotFoundError:
        print(f"\n  Arquivo '{arquivo}' não encontrado.")
        return []
    except Exception as e:
        print(f"\n  Ocorreu um erro ao ler o arquivo: {str(e)}")
        return []


def salvar_linhas(arquivo, cabecalho, linhas):
    """Reescreve o arquivo com o cabeçalho e a lista de linhas fornecida."""
    try:
        with open(arquivo, "w", encoding="utf-8") as arq:
            arq.write(cabecalho + "\n")
            for linha in linhas:
                arq.write(linha + "\n")
    except Exception as e:
        print(f"\n  Erro ao salvar o arquivo: {str(e)}")


def acrescentar_linha(arquivo, linha):
    """Acrescenta uma única linha ao final do arquivo (modo append)."""
    try:
        with open(arquivo, "a", encoding="utf-8") as arq:
            arq.write(linha + "\n")
    except Exception as e:
        print(f"\n  Erro ao gravar no arquivo: {str(e)}")


def proximo_id(arquivo):
    """Gera o próximo ID disponível lendo o arquivo."""
    linhas = ler_linhas(arquivo)
    if not linhas:
        return 1
    maior = 0
    for linha in linhas:
        campos = linha.split(",")
        try:
            id_atual = int(campos[0])
            if id_atual > maior:
                maior = id_atual
        except ValueError:
            pass
    return maior + 1


# =============================================================================
#  MÓDULO: CLIENTES
# =============================================================================

CAB_CLIENTES = "id,nome,cpf,telefone,email"


def clientes_inserir():
    print("\n  [ INSERIR CLIENTE ]")
    separador("-")
    nome = input("  Nome completo : ").strip()
    if not nome:
        print("  Campo obrigatorio. Operacao cancelada.")
        return
    cpf = input("  CPF           : ").strip()
    if not cpf:
        print("  Campo obrigatorio. Operacao cancelada.")
        return
    telefone = input("  Telefone      : ").strip()
    email    = input("  E-mail        : ").strip()

    id_novo = proximo_id(ARQ_CLIENTES)
    linha = f"{id_novo},{nome},{cpf},{telefone},{email}"
    acrescentar_linha(ARQ_CLIENTES, linha)
    print(f"\n  Cliente '{nome}' cadastrado com ID {id_novo}.")


def clientes_listar():
    print("\n  [ LISTA DE CLIENTES ]")
    separador("-")
    linhas = ler_linhas(ARQ_CLIENTES)
    if not linhas:
        print("  Nenhum cliente cadastrado.")
        return
    i = 1
    print(f"  {'ID':<4} {'Nome':<25} {'CPF':<15} {'Telefone':<15} {'E-mail'}")
    separador("-")
    for linha in linhas:
        campos = linha.split(",")
        print(f"  {campos[0]:<4} {campos[1]:<25} {campos[2]:<15} {campos[3]:<15} {campos[4]}")
        i += 1
    separador("-")


def clientes_consultar():
    print("\n  [ CONSULTAR CLIENTE ]")
    separador("-")
    busca = input("  Nome ou parte do nome : ").strip()
    if not busca:
        print("  Campo obrigatorio. Operacao cancelada.")
        return
    linhas = ler_linhas(ARQ_CLIENTES)
    resultados = []
    for linha in linhas:
        if busca.lower() in linha.lower():
            resultados.append(linha.strip())
    if len(resultados) > 0:
        print("\n  Clientes encontrados:")
        separador("-")
        for linha in resultados:
            campos = linha.split(",")
            print(f"  ID       : {campos[0]}")
            print(f"  Nome     : {campos[1]}")
            print(f"  CPF      : {campos[2]}")
            print(f"  Telefone : {campos[3]}")
            print(f"  E-mail   : {campos[4]}")
            separador("-")
    else:
        print(f"  Cliente '{busca}' nao encontrado.")


def clientes_alterar():
    print("\n  [ ALTERAR CLIENTE ]")
    separador("-")
    try:
        id_busca = int(input("  ID do cliente : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    linhas = ler_linhas(ARQ_CLIENTES)
    encontrado = False
    novas_linhas = []

    for linha in linhas:
        campos = linha.split(",")
        if int(campos[0]) == id_busca:
            encontrado = True
            print("  Deixe em branco para manter o valor atual.")
            nome     = input(f"  Nome     [{campos[1]}]: ").strip()
            cpf      = input(f"  CPF      [{campos[2]}]: ").strip()
            telefone = input(f"  Telefone [{campos[3]}]: ").strip()
            email    = input(f"  E-mail   [{campos[4]}]: ").strip()
            if nome:     campos[1] = nome
            if cpf:      campos[2] = cpf
            if telefone: campos[3] = telefone
            if email:    campos[4] = email
            novas_linhas.append(",".join(campos))
            print("  Registro alterado com sucesso!")
        else:
            novas_linhas.append(linha)

    if not encontrado:
        print("  Cliente nao encontrado.")
        return
    salvar_linhas(ARQ_CLIENTES, CAB_CLIENTES, novas_linhas)


def clientes_excluir():
    print("\n  [ EXCLUIR CLIENTE ]")
    separador("-")
    try:
        id_busca = int(input("  ID do cliente : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    linhas = ler_linhas(ARQ_CLIENTES)
    encontrado = False
    novas_linhas = []

    for linha in linhas:
        campos = linha.split(",")
        if int(campos[0]) == id_busca:
            encontrado = True
            print(f"\n  Cliente encontrado: {campos[1]} - CPF: {campos[2]}")
            confirma = input("  Confirma exclusao (s/n)? ").strip().lower()
            if confirma in ["s", "sim"]:
                print("  Cliente excluido com sucesso.")
            else:
                novas_linhas.append(linha)
                print("  Operacao cancelada.")
        else:
            novas_linhas.append(linha)

    if not encontrado:
        print("  Cliente nao encontrado.")
        return
    salvar_linhas(ARQ_CLIENTES, CAB_CLIENTES, novas_linhas)


def clientes_excluir_tudo():
    print("\n  [ EXCLUIR TODOS OS CLIENTES ]")
    separador("-")
    linhas = ler_linhas(ARQ_CLIENTES)
    if not linhas:
        print("  Nenhum cliente cadastrado.")
        return
    confirma = input("  Confirma exclusao de TODOS os clientes (s/n)? ").strip().lower()
    if confirma in ["s", "sim"]:
        salvar_linhas(ARQ_CLIENTES, CAB_CLIENTES, [])
        print("  Todos os clientes foram excluidos.")
    else:
        print("  Operacao cancelada.")


def menu_clientes():
    while True:
        separador()
        print("  MODULO: CLIENTES")
        separador()
        print("  1. Inserir")
        print("  2. Listar todos")
        print("  3. Consultar por nome")
        print("  4. Alterar")
        print("  5. Excluir um cliente")
        print("  6. Excluir todos")
        print("  7. Sair")
        separador()
        opcao = input("  Escolha uma das opcoes do menu: ").strip()

        if   opcao == "1": clientes_inserir()
        elif opcao == "2": clientes_listar()
        elif opcao == "3": clientes_consultar()
        elif opcao == "4": clientes_alterar()
        elif opcao == "5": clientes_excluir()
        elif opcao == "6": clientes_excluir_tudo()
        elif opcao == "7": break
        else: print("  Opcao invalida. Tente novamente.")
        pausar()


# =============================================================================
#  MÓDULO: FORNECEDORES
# =============================================================================

CAB_FORNECEDORES = "id,nome,cnpj,telefone,email"


def fornecedores_inserir():
    print("\n  [ INSERIR FORNECEDOR ]")
    separador("-")
    nome = input("  Razao Social  : ").strip()
    if not nome:
        print("  Campo obrigatorio. Operacao cancelada.")
        return
    cnpj = input("  CNPJ          : ").strip()
    if not cnpj:
        print("  Campo obrigatorio. Operacao cancelada.")
        return
    telefone = input("  Telefone      : ").strip()
    email    = input("  E-mail        : ").strip()

    id_novo = proximo_id(ARQ_FORNECEDORES)
    linha = f"{id_novo},{nome},{cnpj},{telefone},{email}"
    acrescentar_linha(ARQ_FORNECEDORES, linha)
    print(f"\n  Fornecedor '{nome}' cadastrado com ID {id_novo}.")


def fornecedores_listar():
    print("\n  [ LISTA DE FORNECEDORES ]")
    separador("-")
    linhas = ler_linhas(ARQ_FORNECEDORES)
    if not linhas:
        print("  Nenhum fornecedor cadastrado.")
        return
    print(f"  {'ID':<4} {'Nome':<25} {'CNPJ':<18} {'Telefone':<15} {'E-mail'}")
    separador("-")
    for linha in linhas:
        campos = linha.split(",")
        print(f"  {campos[0]:<4} {campos[1]:<25} {campos[2]:<18} {campos[3]:<15} {campos[4]}")
    separador("-")


def fornecedores_consultar():
    print("\n  [ CONSULTAR FORNECEDOR ]")
    separador("-")
    busca = input("  Nome ou parte do nome : ").strip()
    if not busca:
        print("  Campo obrigatorio. Operacao cancelada.")
        return
    linhas = ler_linhas(ARQ_FORNECEDORES)
    resultados = []
    for linha in linhas:
        if busca.lower() in linha.lower():
            resultados.append(linha.strip())
    if len(resultados) > 0:
        print("\n  Fornecedores encontrados:")
        separador("-")
        for linha in resultados:
            campos = linha.split(",")
            print(f"  ID       : {campos[0]}")
            print(f"  Nome     : {campos[1]}")
            print(f"  CNPJ     : {campos[2]}")
            print(f"  Telefone : {campos[3]}")
            print(f"  E-mail   : {campos[4]}")
            separador("-")
    else:
        print(f"  Fornecedor '{busca}' nao encontrado.")


def fornecedores_alterar():
    print("\n  [ ALTERAR FORNECEDOR ]")
    separador("-")
    try:
        id_busca = int(input("  ID do fornecedor : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    linhas = ler_linhas(ARQ_FORNECEDORES)
    encontrado = False
    novas_linhas = []

    for linha in linhas:
        campos = linha.split(",")
        if int(campos[0]) == id_busca:
            encontrado = True
            print("  Deixe em branco para manter o valor atual.")
            nome     = input(f"  Nome     [{campos[1]}]: ").strip()
            cnpj     = input(f"  CNPJ     [{campos[2]}]: ").strip()
            telefone = input(f"  Telefone [{campos[3]}]: ").strip()
            email    = input(f"  E-mail   [{campos[4]}]: ").strip()
            if nome:     campos[1] = nome
            if cnpj:     campos[2] = cnpj
            if telefone: campos[3] = telefone
            if email:    campos[4] = email
            novas_linhas.append(",".join(campos))
            print("  Registro alterado com sucesso!")
        else:
            novas_linhas.append(linha)

    if not encontrado:
        print("  Fornecedor nao encontrado.")
        return
    salvar_linhas(ARQ_FORNECEDORES, CAB_FORNECEDORES, novas_linhas)


def fornecedores_excluir():
    print("\n  [ EXCLUIR FORNECEDOR ]")
    separador("-")
    try:
        id_busca = int(input("  ID do fornecedor : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    linhas = ler_linhas(ARQ_FORNECEDORES)
    encontrado = False
    novas_linhas = []

    for linha in linhas:
        campos = linha.split(",")
        if int(campos[0]) == id_busca:
            encontrado = True
            print(f"\n  Fornecedor encontrado: {campos[1]} - CNPJ: {campos[2]}")
            confirma = input("  Confirma exclusao (s/n)? ").strip().lower()
            if confirma in ["s", "sim"]:
                print("  Fornecedor excluido com sucesso.")
            else:
                novas_linhas.append(linha)
                print("  Operacao cancelada.")
        else:
            novas_linhas.append(linha)

    if not encontrado:
        print("  Fornecedor nao encontrado.")
        return
    salvar_linhas(ARQ_FORNECEDORES, CAB_FORNECEDORES, novas_linhas)


def fornecedores_excluir_tudo():
    print("\n  [ EXCLUIR TODOS OS FORNECEDORES ]")
    separador("-")
    linhas = ler_linhas(ARQ_FORNECEDORES)
    if not linhas:
        print("  Nenhum fornecedor cadastrado.")
        return
    confirma = input("  Confirma exclusao de TODOS os fornecedores (s/n)? ").strip().lower()
    if confirma in ["s", "sim"]:
        salvar_linhas(ARQ_FORNECEDORES, CAB_FORNECEDORES, [])
        print("  Todos os fornecedores foram excluidos.")
    else:
        print("  Operacao cancelada.")


def menu_fornecedores():
    while True:
        separador()
        print("  MODULO: FORNECEDORES")
        separador()
        print("  1. Inserir")
        print("  2. Listar todos")
        print("  3. Consultar por nome")
        print("  4. Alterar")
        print("  5. Excluir um fornecedor")
        print("  6. Excluir todos")
        print("  7. Sair")
        separador()
        opcao = input("  Escolha uma das opcoes do menu: ").strip()

        if   opcao == "1": fornecedores_inserir()
        elif opcao == "2": fornecedores_listar()
        elif opcao == "3": fornecedores_consultar()
        elif opcao == "4": fornecedores_alterar()
        elif opcao == "5": fornecedores_excluir()
        elif opcao == "6": fornecedores_excluir_tudo()
        elif opcao == "7": break
        else: print("  Opcao invalida. Tente novamente.")
        pausar()


# =============================================================================
#  MÓDULO: PRODUTOS
# =============================================================================

CAB_PRODUTOS = "id,nome,categoria,preco,estoque"


def produtos_inserir():
    print("\n  [ INSERIR PRODUTO ]")
    separador("-")
    nome = input("  Nome do produto : ").strip()
    if not nome:
        print("  Campo obrigatorio. Operacao cancelada.")
        return
    categoria = input("  Categoria        : ").strip()
    if not categoria:
        categoria = "Geral"
    try:
        preco = float(input("  Preco (R$)       : ").strip().replace(",", "."))
        if preco <= 0:
            print("  Preco deve ser maior que zero. Operacao cancelada.")
            return
    except ValueError:
        print("  Preco invalido. Operacao cancelada.")
        return
    try:
        estoque = int(input("  Qtd em estoque   : ").strip())
        if estoque < 0:
            print("  Estoque nao pode ser negativo. Operacao cancelada.")
            return
    except ValueError:
        print("  Quantidade invalida. Operacao cancelada.")
        return

    id_novo = proximo_id(ARQ_PRODUTOS)
    linha = f"{id_novo},{nome},{categoria},{preco:.2f},{estoque}"
    acrescentar_linha(ARQ_PRODUTOS, linha)
    print(f"\n  Produto '{nome}' cadastrado com ID {id_novo}.")


def produtos_listar():
    print("\n  [ LISTA DE PRODUTOS ]")
    separador("-")
    linhas = ler_linhas(ARQ_PRODUTOS)
    if not linhas:
        print("  Nenhum produto cadastrado.")
        return
    print(f"  {'ID':<4} {'Nome':<22} {'Categoria':<14} {'Preco':>9} {'Estoque':>8}")
    separador("-")
    for linha in linhas:
        campos = linha.split(",")
        print(f"  {campos[0]:<4} {campos[1]:<22} {campos[2]:<14} "
              f"R${float(campos[3]):>7.2f} {campos[4]:>8}")
    separador("-")


def produtos_consultar():
    print("\n  [ CONSULTAR PRODUTO ]")
    separador("-")
    busca = input("  Nome ou parte do nome : ").strip()
    if not busca:
        print("  Campo obrigatorio. Operacao cancelada.")
        return
    linhas = ler_linhas(ARQ_PRODUTOS)
    resultados = []
    for linha in linhas:
        if busca.lower() in linha.lower():
            resultados.append(linha.strip())
    if len(resultados) > 0:
        print("\n  Produtos encontrados:")
        separador("-")
        for linha in resultados:
            campos = linha.split(",")
            print(f"  ID        : {campos[0]}")
            print(f"  Nome      : {campos[1]}")
            print(f"  Categoria : {campos[2]}")
            print(f"  Preco     : R$ {float(campos[3]):.2f}")
            print(f"  Estoque   : {campos[4]} unidades")
            separador("-")
    else:
        print(f"  Produto '{busca}' nao encontrado.")


def produtos_alterar():
    print("\n  [ ALTERAR PRODUTO ]")
    separador("-")
    try:
        id_busca = int(input("  ID do produto : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    linhas = ler_linhas(ARQ_PRODUTOS)
    encontrado = False
    novas_linhas = []

    for linha in linhas:
        campos = linha.split(",")
        if int(campos[0]) == id_busca:
            encontrado = True
            print("  Deixe em branco para manter o valor atual.")
            nome      = input(f"  Nome      [{campos[1]}]: ").strip()
            categoria = input(f"  Categoria [{campos[2]}]: ").strip()
            preco_str = input(f"  Preco     [{campos[3]}]: ").strip().replace(",", ".")
            est_str   = input(f"  Estoque   [{campos[4]}]: ").strip()
            if nome:      campos[1] = nome
            if categoria: campos[2] = categoria
            if preco_str:
                try:
                    v = float(preco_str)
                    if v > 0:
                        campos[3] = f"{v:.2f}"
                    else:
                        print("  Preco invalido, mantido o anterior.")
                except ValueError:
                    print("  Preco invalido, mantido o anterior.")
            if est_str:
                try:
                    v = int(est_str)
                    if v >= 0:
                        campos[4] = str(v)
                    else:
                        print("  Estoque invalido, mantido o anterior.")
                except ValueError:
                    print("  Estoque invalido, mantido o anterior.")
            novas_linhas.append(",".join(campos))
            print("  Registro alterado com sucesso!")
        else:
            novas_linhas.append(linha)

    if not encontrado:
        print("  Produto nao encontrado.")
        return
    salvar_linhas(ARQ_PRODUTOS, CAB_PRODUTOS, novas_linhas)


def produtos_excluir():
    print("\n  [ EXCLUIR PRODUTO ]")
    separador("-")
    try:
        id_busca = int(input("  ID do produto : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    linhas = ler_linhas(ARQ_PRODUTOS)
    encontrado = False
    novas_linhas = []

    for linha in linhas:
        campos = linha.split(",")
        if int(campos[0]) == id_busca:
            encontrado = True
            print(f"\n  Produto encontrado: {campos[1]} - Estoque: {campos[4]}")
            confirma = input("  Confirma exclusao (s/n)? ").strip().lower()
            if confirma in ["s", "sim"]:
                print("  Produto excluido com sucesso.")
            else:
                novas_linhas.append(linha)
                print("  Operacao cancelada.")
        else:
            novas_linhas.append(linha)

    if not encontrado:
        print("  Produto nao encontrado.")
        return
    salvar_linhas(ARQ_PRODUTOS, CAB_PRODUTOS, novas_linhas)


def produtos_excluir_tudo():
    print("\n  [ EXCLUIR TODOS OS PRODUTOS ]")
    separador("-")
    linhas = ler_linhas(ARQ_PRODUTOS)
    if not linhas:
        print("  Nenhum produto cadastrado.")
        return
    confirma = input("  Confirma exclusao de TODOS os produtos (s/n)? ").strip().lower()
    if confirma in ["s", "sim"]:
        salvar_linhas(ARQ_PRODUTOS, CAB_PRODUTOS, [])
        print("  Todos os produtos foram excluidos.")
    else:
        print("  Operacao cancelada.")


def menu_produtos():
    while True:
        separador()
        print("  MODULO: PRODUTOS")
        separador()
        print("  1. Inserir")
        print("  2. Listar todos")
        print("  3. Consultar por nome")
        print("  4. Alterar")
        print("  5. Excluir um produto")
        print("  6. Excluir todos")
        print("  7. Sair")
        separador()
        opcao = input("  Escolha uma das opcoes do menu: ").strip()

        if   opcao == "1": produtos_inserir()
        elif opcao == "2": produtos_listar()
        elif opcao == "3": produtos_consultar()
        elif opcao == "4": produtos_alterar()
        elif opcao == "5": produtos_excluir()
        elif opcao == "6": produtos_excluir_tudo()
        elif opcao == "7": break
        else: print("  Opcao invalida. Tente novamente.")
        pausar()


# =============================================================================
#  AUXILIARES DE PRODUTO 
# =============================================================================

def buscar_produto_por_id(id_prod):
    """Retorna os campos de um produto como lista, ou None se nao encontrado."""
    linhas = ler_linhas(ARQ_PRODUTOS)
    for linha in linhas:
        campos = linha.split(",")
        if int(campos[0]) == id_prod:
            return campos   # [id, nome, categoria, preco, estoque]
    return None


def atualizar_estoque_produto(id_prod, novo_estoque):
    """Atualiza o campo estoque de um produto no arquivo."""
    linhas = ler_linhas(ARQ_PRODUTOS)
    novas_linhas = []
    for linha in linhas:
        campos = linha.split(",")
        if int(campos[0]) == id_prod:
            campos[4] = str(novo_estoque)
        novas_linhas.append(",".join(campos))
    salvar_linhas(ARQ_PRODUTOS, CAB_PRODUTOS, novas_linhas)


# =============================================================================
#  MÓDULO: VENDAS
# =============================================================================

CAB_VENDAS = "id,cliente_id,cliente_nome,produto_id,produto_nome,quantidade,preco_unit,total"


def vendas_registrar():
    print("\n  [ REGISTRAR VENDA ]")
    separador("-")

    clientes = ler_linhas(ARQ_CLIENTES)
    if not clientes:
        print("  Nenhum cliente cadastrado. Cadastre um cliente antes.")
        return
    print("  Clientes disponiveis:")
    for linha in clientes:
        campos = linha.split(",")
        print(f"    [{campos[0]}] {campos[1]}")

    try:
        id_cli = int(input("  ID do cliente  : ").strip())
    except ValueError:
        print("  ID invalido.")
        return
    cli_linha = None
    for linha in clientes:
        if int(linha.split(",")[0]) == id_cli:
            cli_linha = linha
            break
    if not cli_linha:
        print("  Cliente nao encontrado.")
        return
    cli = cli_linha.split(",")

    produtos = ler_linhas(ARQ_PRODUTOS)
    if not produtos:
        print("  Nenhum produto cadastrado. Cadastre um produto antes.")
        return
    print("\n  Produtos disponiveis:")
    for linha in produtos:
        campos = linha.split(",")
        print(f"    [{campos[0]}] {campos[1]} | R$ {float(campos[3]):.2f} | estoque: {campos[4]}")

    try:
        id_prod = int(input("  ID do produto  : ").strip())
    except ValueError:
        print("  ID invalido.")
        return
    prod = buscar_produto_por_id(id_prod)
    if not prod:
        print("  Produto nao encontrado.")
        return
    if int(prod[4]) == 0:
        print("  Produto sem estoque disponivel.")
        return

    try:
        qtd = int(input(f"  Quantidade (max {prod[4]}): ").strip())
        if qtd <= 0 or qtd > int(prod[4]):
            print("  Quantidade invalida.")
            return
    except ValueError:
        print("  Quantidade invalida.")
        return

    novo_estoque = int(prod[4]) - qtd
    atualizar_estoque_produto(id_prod, novo_estoque)

    preco_unit = float(prod[3])
    total      = preco_unit * qtd
    id_novo    = proximo_id(ARQ_VENDAS)

    linha = f"{id_novo},{cli[0]},{cli[1]},{prod[0]},{prod[1]},{qtd},{preco_unit:.2f},{total:.2f}"
    acrescentar_linha(ARQ_VENDAS, linha)
    print(f"\n  Venda ID {id_novo} registrada. Total: R$ {total:.2f}")
    print(f"  Novo estoque de '{prod[1]}': {novo_estoque}")


def vendas_listar():
    print("\n  [ LISTA DE VENDAS ]")
    separador("-")
    linhas = ler_linhas(ARQ_VENDAS)
    if not linhas:
        print("  Nenhuma venda registrada.")
        return
    print(f"  {'ID':<4} {'Cliente':<20} {'Produto':<20} {'Qtd':>4} {'Unit':>9} {'Total':>10}")
    separador("-")
    for linha in linhas:
        c = linha.split(",")
        print(f"  {c[0]:<4} {c[2]:<20} {c[4]:<20} "
              f"{c[5]:>4} R${float(c[6]):>7.2f} R${float(c[7]):>8.2f}")
    separador("-")


def vendas_consultar():
    print("\n  [ CONSULTAR VENDA ]")
    separador("-")
    busca = input("  Nome do cliente ou produto : ").strip()
    if not busca:
        print("  Campo obrigatorio. Operacao cancelada.")
        return
    linhas = ler_linhas(ARQ_VENDAS)
    resultados = []
    for linha in linhas:
        if busca.lower() in linha.lower():
            resultados.append(linha.strip())
    if len(resultados) > 0:
        print("\n  Vendas encontradas:")
        separador("-")
        for linha in resultados:
            c = linha.split(",")
            print(f"  ID           : {c[0]}")
            print(f"  Cliente      : {c[2]} (ID {c[1]})")
            print(f"  Produto      : {c[4]} (ID {c[3]})")
            print(f"  Quantidade   : {c[5]}")
            print(f"  Preco unit.  : R$ {float(c[6]):.2f}")
            print(f"  Total        : R$ {float(c[7]):.2f}")
            separador("-")
    else:
        print(f"  Nenhuma venda encontrada para '{busca}'.")


def vendas_excluir():
    print("\n  [ EXCLUIR VENDA ]")
    separador("-")
    try:
        id_busca = int(input("  ID da venda : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    linhas = ler_linhas(ARQ_VENDAS)
    encontrado = False
    novas_linhas = []

    for linha in linhas:
        campos = linha.split(",")
        if int(campos[0]) == id_busca:
            encontrado = True
            print(f"\n  Venda encontrada: ID {campos[0]} | {campos[2]} | {campos[4]} | Qtd: {campos[5]}")
            confirma = input("  Confirma exclusao? O estoque sera restaurado (s/n)? ").strip().lower()
            if confirma in ["s", "sim"]:
                prod = buscar_produto_por_id(int(campos[3]))
                if prod:
                    estoque_restaurado = int(prod[4]) + int(campos[5])
                    atualizar_estoque_produto(int(campos[3]), estoque_restaurado)
                print("  Venda excluida e estoque restaurado.")
            else:
                novas_linhas.append(linha)
                print("  Operacao cancelada.")
        else:
            novas_linhas.append(linha)

    if not encontrado:
        print("  Venda nao encontrada.")
        return
    salvar_linhas(ARQ_VENDAS, CAB_VENDAS, novas_linhas)


def vendas_excluir_tudo():
    print("\n  [ EXCLUIR TODAS AS VENDAS ]")
    separador("-")
    linhas = ler_linhas(ARQ_VENDAS)
    if not linhas:
        print("  Nenhuma venda registrada.")
        return
    confirma = input("  Confirma? Os estoques serao restaurados (s/n)? ").strip().lower()
    if confirma in ["s", "sim"]:
        for linha in linhas:
            campos = linha.split(",")
            prod = buscar_produto_por_id(int(campos[3]))
            if prod:
                estoque_restaurado = int(prod[4]) + int(campos[5])
                atualizar_estoque_produto(int(campos[3]), estoque_restaurado)
        salvar_linhas(ARQ_VENDAS, CAB_VENDAS, [])
        print("  Todas as vendas excluidas e estoques restaurados.")
    else:
        print("  Operacao cancelada.")


def menu_vendas():
    while True:
        separador()
        print("  MODULO: VENDAS")
        separador()
        print("  1. Registrar venda")
        print("  2. Listar todas")
        print("  3. Consultar por cliente ou produto")
        print("  4. Excluir uma venda")
        print("  5. Excluir todas")
        print("  6. Sair")
        separador()
        opcao = input("  Escolha uma das opcoes do menu: ").strip()

        if   opcao == "1": vendas_registrar()
        elif opcao == "2": vendas_listar()
        elif opcao == "3": vendas_consultar()
        elif opcao == "4": vendas_excluir()
        elif opcao == "5": vendas_excluir_tudo()
        elif opcao == "6": break
        else: print("  Opcao invalida. Tente novamente.")
        pausar()


# =============================================================================
#  MÓDULO: COMPRAS
# =============================================================================

CAB_COMPRAS = "id,fornecedor_id,fornecedor_nome,produto_id,produto_nome,quantidade,custo_unit,total"


def compras_registrar():
    print("\n  [ REGISTRAR COMPRA ]")
    separador("-")

    fornecedores = ler_linhas(ARQ_FORNECEDORES)
    if not fornecedores:
        print("  Nenhum fornecedor cadastrado. Cadastre um fornecedor antes.")
        return
    print("  Fornecedores disponiveis:")
    for linha in fornecedores:
        campos = linha.split(",")
        print(f"    [{campos[0]}] {campos[1]}")

    try:
        id_forn = int(input("  ID do fornecedor : ").strip())
    except ValueError:
        print("  ID invalido.")
        return
    forn_linha = None
    for linha in fornecedores:
        if int(linha.split(",")[0]) == id_forn:
            forn_linha = linha
            break
    if not forn_linha:
        print("  Fornecedor nao encontrado.")
        return
    forn = forn_linha.split(",")

    produtos = ler_linhas(ARQ_PRODUTOS)
    if not produtos:
        print("  Nenhum produto cadastrado. Cadastre um produto antes.")
        return
    print("\n  Produtos disponiveis:")
    for linha in produtos:
        campos = linha.split(",")
        print(f"    [{campos[0]}] {campos[1]} | estoque atual: {campos[4]}")

    try:
        id_prod = int(input("  ID do produto    : ").strip())
    except ValueError:
        print("  ID invalido.")
        return
    prod = buscar_produto_por_id(id_prod)
    if not prod:
        print("  Produto nao encontrado.")
        return

    try:
        qtd = int(input("  Quantidade comprada : ").strip())
        if qtd <= 0:
            print("  Quantidade invalida.")
            return
    except ValueError:
        print("  Quantidade invalida.")
        return

    try:
        custo = float(input("  Custo unitario (R$) : ").strip().replace(",", "."))
        if custo <= 0:
            print("  Custo invalido.")
            return
    except ValueError:
        print("  Custo invalido.")
        return

    novo_estoque = int(prod[4]) + qtd
    atualizar_estoque_produto(id_prod, novo_estoque)

    total   = custo * qtd
    id_novo = proximo_id(ARQ_COMPRAS)

    linha = f"{id_novo},{forn[0]},{forn[1]},{prod[0]},{prod[1]},{qtd},{custo:.2f},{total:.2f}"
    acrescentar_linha(ARQ_COMPRAS, linha)
    print(f"\n  Compra ID {id_novo} registrada. Total: R$ {total:.2f}")
    print(f"  Novo estoque de '{prod[1]}': {novo_estoque}")


def compras_listar():
    print("\n  [ LISTA DE COMPRAS ]")
    separador("-")
    linhas = ler_linhas(ARQ_COMPRAS)
    if not linhas:
        print("  Nenhuma compra registrada.")
        return
    print(f"  {'ID':<4} {'Fornecedor':<20} {'Produto':<20} {'Qtd':>4} {'Custo':>9} {'Total':>10}")
    separador("-")
    for linha in linhas:
        c = linha.split(",")
        print(f"  {c[0]:<4} {c[2]:<20} {c[4]:<20} "
              f"{c[5]:>4} R${float(c[6]):>7.2f} R${float(c[7]):>8.2f}")
    separador("-")


def compras_consultar():
    print("\n  [ CONSULTAR COMPRA ]")
    separador("-")
    busca = input("  Nome do fornecedor ou produto : ").strip()
    if not busca:
        print("  Campo obrigatorio. Operacao cancelada.")
        return
    linhas = ler_linhas(ARQ_COMPRAS)
    resultados = []
    for linha in linhas:
        if busca.lower() in linha.lower():
            resultados.append(linha.strip())
    if len(resultados) > 0:
        print("\n  Compras encontradas:")
        separador("-")
        for linha in resultados:
            c = linha.split(",")
            print(f"  ID             : {c[0]}")
            print(f"  Fornecedor     : {c[2]} (ID {c[1]})")
            print(f"  Produto        : {c[4]} (ID {c[3]})")
            print(f"  Quantidade     : {c[5]}")
            print(f"  Custo unit.    : R$ {float(c[6]):.2f}")
            print(f"  Total          : R$ {float(c[7]):.2f}")
            separador("-")
    else:
        print(f"  Nenhuma compra encontrada para '{busca}'.")


def compras_excluir():
    print("\n  [ EXCLUIR COMPRA ]")
    separador("-")
    try:
        id_busca = int(input("  ID da compra : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    linhas = ler_linhas(ARQ_COMPRAS)
    encontrado = False
    novas_linhas = []

    for linha in linhas:
        campos = linha.split(",")
        if int(campos[0]) == id_busca:
            encontrado = True
            print(f"\n  Compra encontrada: ID {campos[0]} | {campos[2]} | {campos[4]} | Qtd: {campos[5]}")
            confirma = input("  Confirma exclusao? O estoque sera revertido (s/n)? ").strip().lower()
            if confirma in ["s", "sim"]:
                prod = buscar_produto_por_id(int(campos[3]))
                if prod:
                    estoque_revertido = max(0, int(prod[4]) - int(campos[5]))
                    atualizar_estoque_produto(int(campos[3]), estoque_revertido)
                print("  Compra excluida e estoque ajustado.")
            else:
                novas_linhas.append(linha)
                print("  Operacao cancelada.")
        else:
            novas_linhas.append(linha)

    if not encontrado:
        print("  Compra nao encontrada.")
        return
    salvar_linhas(ARQ_COMPRAS, CAB_COMPRAS, novas_linhas)


def compras_excluir_tudo():
    print("\n  [ EXCLUIR TODAS AS COMPRAS ]")
    separador("-")
    linhas = ler_linhas(ARQ_COMPRAS)
    if not linhas:
        print("  Nenhuma compra registrada.")
        return
    confirma = input("  Confirma? Os estoques serao revertidos (s/n)? ").strip().lower()
    if confirma in ["s", "sim"]:
        for linha in linhas:
            campos = linha.split(",")
            prod = buscar_produto_por_id(int(campos[3]))
            if prod:
                estoque_revertido = max(0, int(prod[4]) - int(campos[5]))
                atualizar_estoque_produto(int(campos[3]), estoque_revertido)
        salvar_linhas(ARQ_COMPRAS, CAB_COMPRAS, [])
        print("  Todas as compras excluidas e estoques ajustados.")
    else:
        print("  Operacao cancelada.")


def menu_compras():
    while True:
        separador()
        print("  MODULO: COMPRAS")
        separador()
        print("  1. Registrar compra")
        print("  2. Listar todas")
        print("  3. Consultar por fornecedor ou produto")
        print("  4. Excluir uma compra")
        print("  5. Excluir todas")
        print("  6. Sair")
        separador()
        opcao = input("  Escolha uma das opcoes do menu: ").strip()

        if   opcao == "1": compras_registrar()
        elif opcao == "2": compras_listar()
        elif opcao == "3": compras_consultar()
        elif opcao == "4": compras_excluir()
        elif opcao == "5": compras_excluir_tudo()
        elif opcao == "6": break
        else: print("  Opcao invalida. Tente novamente.")
        pausar()


# =============================================================================
#  INICIALIZAÇÃO DOS ARQUIVOS
# =============================================================================

def inicializar_arquivos():
    """Garante que todos os arquivos de dados existam com seus cabecalhos."""
    garantir_arquivo(ARQ_CLIENTES,     CAB_CLIENTES)
    garantir_arquivo(ARQ_FORNECEDORES, CAB_FORNECEDORES)
    garantir_arquivo(ARQ_PRODUTOS,     CAB_PRODUTOS)
    garantir_arquivo(ARQ_VENDAS,       CAB_VENDAS)
    garantir_arquivo(ARQ_COMPRAS,      CAB_COMPRAS)


# =============================================================================
#  MENU PRINCIPAL
# =============================================================================

def main():
    inicializar_arquivos()

    while True:
        separador()
        print("        LOJA DE ROUPAS - SISTEMA DE GESTAO")
        print("        (Dados persistidos em arquivo de texto)")
        separador()
        print("  1. Clientes")
        print("  2. Fornecedores")
        print("  3. Produtos")
        print("  4. Vendas")
        print("  5. Compras")
        print("  6. Sair")
        separador()
        opcao = input("  Escolha uma das opcoes do menu: ").strip()

        if   opcao == "1": menu_clientes()
        elif opcao == "2": menu_fornecedores()
        elif opcao == "3": menu_produtos()
        elif opcao == "4": menu_vendas()
        elif opcao == "5": menu_compras()
        elif opcao == "6":
            print("\n  Encerrando o sistema. Ate logo!\n")
            break
        else:
            print("  Opcao invalida. Tente novamente.")


# =============================================================================
#  INICIALIZAÇÃO
# =============================================================================

if __name__ == "__main__":
    main()