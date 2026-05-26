# =============================================================================
#  LOJA DE ROUPAS — CRUD COM BANCO DE DADOS SQLITE 
# =============================================================================

import sqlite3
import os

NOME_BANCO = "loja_roupas.db"

# =============================================================================
#  UTILITÁRIOS GERAIS
# =============================================================================

def separador(char="=", largura=60):
    print("  " + char * largura)

def pausar():
    input("\n  Pressione ENTER para continuar...")

def conectar():
    """Retorna uma conexão com o banco de dados SQLite."""
    conn = sqlite3.connect(NOME_BANCO)
    # Habilita o suporte a chaves estrangeiras no SQLite
    conn.execute("PRAGMA foreign_keys = 1")
    return conn

def inicializar_banco():
    """Cria as tabelas do banco de dados se elas não existirem."""
    tabelas = [
        """CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT NOT NULL,
            telefone TEXT,
            email TEXT
        );""",
        """CREATE TABLE IF NOT EXISTS fornecedores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cnpj TEXT NOT NULL,
            telefone TEXT,
            email TEXT
        );""",
        """CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            categoria TEXT,
            preco REAL NOT NULL,
            estoque INTEGER NOT NULL DEFAULT 0
        );""",
        """CREATE TABLE IF NOT EXISTS vendas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            produto_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,
            preco_unit REAL NOT NULL,
            total REAL NOT NULL,
            FOREIGN KEY(cliente_id) REFERENCES clientes(id),
            FOREIGN KEY(produto_id) REFERENCES produtos(id)
        );""",
        """CREATE TABLE IF NOT EXISTS compras (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fornecedor_id INTEGER NOT NULL,
            produto_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,
            custo_unit REAL NOT NULL,
            total REAL NOT NULL,
            FOREIGN KEY(fornecedor_id) REFERENCES fornecedores(id),
            FOREIGN KEY(produto_id) REFERENCES produtos(id)
        );"""
    ]
    with conectar() as conn:
        cursor = conn.cursor()
        for cmd in tabelas:
            cursor.execute(cmd)
        conn.commit()


# =============================================================================
#  MÓDULO: CLIENTES
# =============================================================================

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

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO clientes (nome, cpf, telefone, email) VALUES (?, ?, ?, ?)", (nome, cpf, telefone, email))
        conn.commit()
        print(f"\n  Cliente '{nome}' cadastrado com ID {cursor.lastrowid}.")

def clientes_listar():
    print("\n  [ LISTA DE CLIENTES ]")
    separador("-")
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, cpf, telefone, email FROM clientes")
        linhas = cursor.fetchall()

    if not linhas:
        print("  Nenhum cliente cadastrado.")
        return

    print(f"  {'ID':<4} {'Nome':<25} {'CPF':<15} {'Telefone':<15} {'E-mail'}")
    separador("-")
    for c in linhas:
        print(f"  {c[0]:<4} {c[1]:<25} {c[2]:<15} {c[3]:<15} {c[4]}")
    separador("-")

def clientes_consultar():
    print("\n  [ CONSULTAR CLIENTE ]")
    separador("-")
    busca = input("  Nome ou parte do nome : ").strip()
    if not busca:
        print("  Campo obrigatorio. Operacao cancelada.")
        return

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clientes WHERE nome LIKE ?", (f"%{busca}%",))
        resultados = cursor.fetchall()

    if resultados:
        print("\n  Clientes encontrados:")
        separador("-")
        for c in resultados:
            print(f"  ID       : {c[0]}\n  Nome     : {c[1]}\n  CPF      : {c[2]}\n  Telefone : {c[3]}\n  E-mail   : {c[4]}")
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

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clientes WHERE id = ?", (id_busca,))
        c = cursor.fetchone()

        if not c:
            print("  Cliente nao encontrado.")
            return

        print("  Deixe em branco para manter o valor atual.")
        nome  = input(f"  Nome     [{c[1]}]: ").strip() or c[1]
        cpf   = input(f"  CPF      [{c[2]}]: ").strip() or c[2]
        fone  = input(f"  Telefone [{c[3]}]: ").strip() or c[3]
        email = input(f"  E-mail   [{c[4]}]: ").strip() or c[4]

        cursor.execute("UPDATE clientes SET nome = ?, cpf = ?, telefone = ?, email = ? WHERE id = ?", (nome, cpf, fone, email, id_busca))
        conn.commit()
        print("  Registro alterado com sucesso!")

def clientes_excluir():
    print("\n  [ EXCLUIR CLIENTE ]")
    separador("-")
    try:
        id_busca = int(input("  ID do cliente : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT nome FROM clientes WHERE id = ?", (id_busca,))
        c = cursor.fetchone()

        if not c:
            print("  Cliente nao encontrado.")
            return

        confirma = input(f"  Confirma exclusao do cliente '{c[0]}' (s/n)? ").strip().lower()
        if confirma in ["s", "sim"]:
            cursor.execute("DELETE FROM clientes WHERE id = ?", (id_busca,))
            conn.commit()
            print("  Cliente excluido com sucesso.")
        else:
            print("  Operacao cancelada.")

def clientes_excluir_tudo():
    print("\n  [ EXCLUIR TODOS OS CLIENTES ]")
    separador("-")
    confirma = input("  Confirma exclusao de TODOS os clientes (s/n)? ").strip().lower()
    if confirma in ["s", "sim"]:
        with conectar() as conn:
            conn.execute("DELETE FROM clientes")
            conn.commit()
        print("  Todos os clientes foram excluidos.")
    else:
        print("  Operacao cancelada.")

def menu_clientes():
    while True:
        print("\n")
        separador()
        print("  MODULO: CLIENTES")
        separador()
        print("  1. Inserir\n  2. Listar todos\n  3. Consultar por nome\n  4. Alterar\n  5. Excluir um cliente\n  6. Excluir todos\n  7. Sair")
        separador()
        opcao = input("  Escolha uma das opcoes: ").strip()

        if opcao == "1": clientes_inserir()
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

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO fornecedores (nome, cnpj, telefone, email) VALUES (?, ?, ?, ?)", (nome, cnpj, telefone, email))
        conn.commit()
        print(f"\n  Fornecedor '{nome}' cadastrado com ID {cursor.lastrowid}.")

def fornecedores_listar():
    print("\n  [ LISTA DE FORNECEDORES ]")
    separador("-")
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, cnpj, telefone, email FROM fornecedores")
        linhas = cursor.fetchall()

    if not linhas:
        print("  Nenhum fornecedor cadastrado.")
        return

    print(f"  {'ID':<4} {'Nome':<25} {'CNPJ':<18} {'Telefone':<15} {'E-mail'}")
    separador("-")
    for f in linhas:
        print(f"  {f[0]:<4} {f[1]:<25} {f[2]:<18} {f[3]:<15} {f[4]}")
    separador("-")

def fornecedores_consultar():
    print("\n  [ CONSULTAR FORNECEDOR ]")
    separador("-")
    busca = input("  Nome ou parte do nome : ").strip()
    if not busca: return

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM fornecedores WHERE nome LIKE ?", (f"%{busca}%",))
        resultados = cursor.fetchall()

    if resultados:
        print("\n  Fornecedores encontrados:")
        separador("-")
        for f in resultados:
            print(f"  ID       : {f[0]}\n  Nome     : {f[1]}\n  CNPJ     : {f[2]}\n  Telefone : {f[3]}\n  E-mail   : {f[4]}")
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

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM fornecedores WHERE id = ?", (id_busca,))
        f = cursor.fetchone()

        if not f:
            print("  Fornecedor nao encontrado.")
            return

        print("  Deixe em branco para manter o valor atual.")
        nome  = input(f"  Nome     [{f[1]}]: ").strip() or f[1]
        cnpj  = input(f"  CNPJ     [{f[2]}]: ").strip() or f[2]
        fone  = input(f"  Telefone [{f[3]}]: ").strip() or f[3]
        email = input(f"  E-mail   [{f[4]}]: ").strip() or f[4]

        cursor.execute("UPDATE fornecedores SET nome = ?, cnpj = ?, telefone = ?, email = ? WHERE id = ?", (nome, cnpj, fone, email, id_busca))
        conn.commit()
        print("  Registro alterado com sucesso!")

def fornecedores_excluir():
    print("\n  [ EXCLUIR FORNECEDOR ]")
    separador("-")
    try:
        id_busca = int(input("  ID do fornecedor : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT nome FROM fornecedores WHERE id = ?", (id_busca,))
        f = cursor.fetchone()

        if not f:
            print("  Fornecedor nao encontrado.")
            return

        confirma = input(f"  Confirma exclusao de '{f[0]}' (s/n)? ").strip().lower()
        if confirma in ["s", "sim"]:
            cursor.execute("DELETE FROM fornecedores WHERE id = ?", (id_busca,))
            conn.commit()
            print("  Fornecedor excluido com sucesso.")
        else:
            print("  Operacao cancelada.")

def fornecedores_excluir_tudo():
    print("\n  [ EXCLUIR TODOS OS FORNECEDORES ]")
    separador("-")
    confirma = input("  Confirma exclusao de TODOS os fornecedores (s/n)? ").strip().lower()
    if confirma in ["s", "sim"]:
        with conectar() as conn:
            conn.execute("DELETE FROM fornecedores")
            conn.commit()
        print("  Todos os fornecedores foram excluidos.")
    else:
        print("  Operacao cancelada.")

def menu_fornecedores():
    while True:
        print("\n")
        separador()
        print("  MODULO: FORNECEDORES")
        separador()
        print("  1. Inserir\n  2. Listar todos\n  3. Consultar por nome\n  4. Alterar\n  5. Excluir um fornecedor\n  6. Excluir todos\n  7. Sair")
        separador()
        opcao = input("  Escolha uma opcao: ").strip()

        if opcao == "1": fornecedores_inserir()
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

def produtos_inserir():
    print("\n  [ INSERIR PRODUTO ]")
    separador("-")
    nome = input("  Nome do produto : ").strip()
    if not nome:
        print("  Campo obrigatorio.")
        return
    categoria = input("  Categoria       : ").strip() or "Geral"
    
    try:
        preco = float(input("  Preco (R$)      : ").strip().replace(",", "."))
        estoque = int(input("  Qtd em estoque  : ").strip())
        if preco <= 0 or estoque < 0: raise ValueError
    except ValueError:
        print("  Valores invalidos. Operacao cancelada.")
        return

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO produtos (nome, categoria, preco, estoque) VALUES (?, ?, ?, ?)", (nome, categoria, preco, estoque))
        conn.commit()
        print(f"\n  Produto '{nome}' cadastrado com ID {cursor.lastrowid}.")

def produtos_listar():
    print("\n  [ LISTA DE PRODUTOS ]")
    separador("-")
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, categoria, preco, estoque FROM produtos")
        linhas = cursor.fetchall()

    if not linhas:
        print("  Nenhum produto cadastrado.")
        return

    print(f"  {'ID':<4} {'Nome':<22} {'Categoria':<14} {'Preco':>9} {'Estoque':>8}")
    separador("-")
    for p in linhas:
        print(f"  {p[0]:<4} {p[1]:<22} {p[2]:<14} R${p[3]:>7.2f} {p[4]:>8}")
    separador("-")

def produtos_consultar():
    print("\n  [ CONSULTAR PRODUTO ]")
    separador("-")
    busca = input("  Nome ou parte do nome : ").strip()
    if not busca: return

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM produtos WHERE nome LIKE ?", (f"%{busca}%",))
        resultados = cursor.fetchall()

    if resultados:
        print("\n  Produtos encontrados:")
        separador("-")
        for p in resultados:
            print(f"  ID        : {p[0]}\n  Nome      : {p[1]}\n  Categoria : {p[2]}\n  Preco     : R$ {p[3]:.2f}\n  Estoque   : {p[4]}")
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

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM produtos WHERE id = ?", (id_busca,))
        p = cursor.fetchone()

        if not p:
            print("  Produto nao encontrado.")
            return

        print("  Deixe em branco para manter o valor atual.")
        nome = input(f"  Nome      [{p[1]}]: ").strip() or p[1]
        categoria = input(f"  Categoria [{p[2]}]: ").strip() or p[2]
        
        preco_str = input(f"  Preco     [{p[3]}]: ").strip().replace(",", ".")
        try:
            preco = float(preco_str) if preco_str else p[3]
        except ValueError:
            preco = p[3]

        est_str = input(f"  Estoque   [{p[4]}]: ").strip()
        try:
            estoque = int(est_str) if est_str else p[4]
        except ValueError:
            estoque = p[4]

        cursor.execute("UPDATE produtos SET nome = ?, categoria = ?, preco = ?, estoque = ? WHERE id = ?", (nome, categoria, preco, estoque, id_busca))
        conn.commit()
        print("  Registro alterado com sucesso!")

def produtos_excluir():
    print("\n  [ EXCLUIR PRODUTO ]")
    separador("-")
    try:
        id_busca = int(input("  ID do produto : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT nome FROM produtos WHERE id = ?", (id_busca,))
        p = cursor.fetchone()

        if not p:
            print("  Produto nao encontrado.")
            return

        confirma = input(f"  Confirma exclusao de '{p[0]}' (s/n)? ").strip().lower()
        if confirma in ["s", "sim"]:
            cursor.execute("DELETE FROM produtos WHERE id = ?", (id_busca,))
            conn.commit()
            print("  Produto excluido com sucesso.")
        else:
            print("  Operacao cancelada.")

def produtos_excluir_tudo():
    print("\n  [ EXCLUIR TODOS OS PRODUTOS ]")
    separador("-")
    confirma = input("  Confirma exclusao de TODOS os produtos (s/n)? ").strip().lower()
    if confirma in ["s", "sim"]:
        with conectar() as conn:
            conn.execute("DELETE FROM produtos")
            conn.commit()
        print("  Todos os produtos foram excluidos.")
    else:
        print("  Operacao cancelada.")

def menu_produtos():
    while True:
        print("\n")
        separador()
        print("  MODULO: PRODUTOS")
        separador()
        print("  1. Inserir\n  2. Listar todos\n  3. Consultar por nome\n  4. Alterar\n  5. Excluir um produto\n  6. Excluir todos\n  7. Sair")
        separador()
        opcao = input("  Escolha uma opcao: ").strip()

        if opcao == "1": produtos_inserir()
        elif opcao == "2": produtos_listar()
        elif opcao == "3": produtos_consultar()
        elif opcao == "4": produtos_alterar()
        elif opcao == "5": produtos_excluir()
        elif opcao == "6": produtos_excluir_tudo()
        elif opcao == "7": break
        else: print("  Opcao invalida. Tente novamente.")
        pausar()


# =============================================================================
#  MÓDULO: VENDAS
# =============================================================================

def vendas_registrar():
    print("\n  [ REGISTRAR VENDA ]")
    separador("-")

    try:
        id_cli = int(input("  ID do cliente  : ").strip())
        id_prod = int(input("  ID do produto  : ").strip())
    except ValueError:
        print("  IDs invalidos.")
        return

    with conectar() as conn:
        cursor = conn.cursor()
        
        # Verifica se cliente existe
        cursor.execute("SELECT id FROM clientes WHERE id = ?", (id_cli,))
        if not cursor.fetchone():
            print("  Cliente nao encontrado.")
            return

        # Verifica Produto e Estoque
        cursor.execute("SELECT nome, preco, estoque FROM produtos WHERE id = ?", (id_prod,))
        prod = cursor.fetchone()
        
        if not prod:
            print("  Produto nao encontrado.")
            return
            
        nome_prod, preco_unit, estoque_atual = prod
        
        if estoque_atual == 0:
            print("  Produto sem estoque disponivel.")
            return

        try:
            qtd = int(input(f"  Quantidade (max {estoque_atual}): ").strip())
            if qtd <= 0 or qtd > estoque_atual:
                print("  Quantidade invalida.")
                return
        except ValueError:
            print("  Quantidade invalida.")
            return

        total = preco_unit * qtd
        
        # Registra venda
        cursor.execute("INSERT INTO vendas (cliente_id, produto_id, quantidade, preco_unit, total) VALUES (?, ?, ?, ?, ?)", (id_cli, id_prod, qtd, preco_unit, total))
        id_venda = cursor.lastrowid
        
        # Atualiza estoque
        cursor.execute("UPDATE produtos SET estoque = estoque - ? WHERE id = ?", (qtd, id_prod))
        conn.commit()
        
        print(f"\n  Venda ID {id_venda} registrada! Total: R$ {total:.2f}")
        print(f"  Novo estoque de '{nome_prod}': {estoque_atual - qtd}")

def vendas_listar():
    print("\n  [ LISTA DE VENDAS ]")
    separador("-")
    query = """
    SELECT v.id, c.nome, p.nome, v.quantidade, v.preco_unit, v.total
    FROM vendas v
    JOIN clientes c ON v.cliente_id = c.id
    JOIN produtos p ON v.produto_id = p.id
    """
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        linhas = cursor.fetchall()

    if not linhas:
        print("  Nenhuma venda registrada.")
        return

    print(f"  {'ID':<4} {'Cliente':<20} {'Produto':<20} {'Qtd':>4} {'Unit':>9} {'Total':>10}")
    separador("-")
    for v in linhas:
        print(f"  {v[0]:<4} {v[1]:<20} {v[2]:<20} {v[3]:>4} R${v[4]:>7.2f} R${v[5]:>8.2f}")
    separador("-")

def vendas_excluir():
    print("\n  [ EXCLUIR VENDA E ESTORNAR ESTOQUE ]")
    separador("-")
    try:
        id_busca = int(input("  ID da venda : ").strip())
    except ValueError:
        print("  ID invalido.")
        return

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT produto_id, quantidade FROM vendas WHERE id = ?", (id_busca,))
        venda = cursor.fetchone()

        if not venda:
            print("  Venda nao encontrada.")
            return

        confirma = input("  Confirma exclusao? O estoque sera restaurado (s/n)? ").strip().lower()
        if confirma in ["s", "sim"]:
            # Devolve o estoque
            cursor.execute("UPDATE produtos SET estoque = estoque + ? WHERE id = ?", (venda[1], venda[0]))
            # Apaga a venda
            cursor.execute("DELETE FROM vendas WHERE id = ?", (id_busca,))
            conn.commit()
            print("  Venda excluida e estoque restaurado.")
        else:
            print("  Operacao cancelada.")

def menu_vendas():
    while True:
        print("\n")
        separador()
        print("  MODULO: VENDAS")
        separador()
        print("  1. Registrar venda\n  2. Listar todas\n  3. Excluir uma venda (Estornar)\n  4. Sair")
        separador()
        opcao = input("  Escolha uma opcao: ").strip()

        if opcao == "1": vendas_registrar()
        elif opcao == "2": vendas_listar()
        elif opcao == "3": vendas_excluir()
        elif opcao == "4": break
        else: print("  Opcao invalida. Tente novamente.")
        pausar()


# =============================================================================
#  MÓDULO: COMPRAS
# =============================================================================

def compras_registrar():
    print("\n  [ REGISTRAR COMPRA ]")
    separador("-")

    try:
        id_forn = int(input("  ID do fornecedor : ").strip())
        id_prod = int(input("  ID do produto    : ").strip())
    except ValueError:
        print("  IDs invalidos.")
        return

    with conectar() as conn:
        cursor = conn.cursor()
        
        # Verifica Fornecedor
        cursor.execute("SELECT id FROM fornecedores WHERE id = ?", (id_forn,))
        if not cursor.fetchone():
            print("  Fornecedor nao encontrado.")
            return

        # Verifica Produto
        cursor.execute("SELECT nome, estoque FROM produtos WHERE id = ?", (id_prod,))
        prod = cursor.fetchone()
        
        if not prod:
            print("  Produto nao encontrado.")
            return
            
        nome_prod, estoque_atual = prod

        try:
            qtd = int(input("  Quantidade comprada : ").strip())
            custo = float(input("  Custo unitario (R$) : ").strip().replace(",", "."))
            if qtd <= 0 or custo <= 0: raise ValueError
        except ValueError:
            print("  Valores invalidos.")
            return

        total = custo * qtd
        
        # Registra compra
        cursor.execute("INSERT INTO compras (fornecedor_id, produto_id, quantidade, custo_unit, total) VALUES (?, ?, ?, ?, ?)", (id_forn, id_prod, qtd, custo, total))
        id_compra = cursor.lastrowid
        
        # Atualiza estoque
        cursor.execute("UPDATE produtos SET estoque = estoque + ? WHERE id = ?", (qtd, id_prod))
        conn.commit()
        
        print(f"\n  Compra ID {id_compra} registrada! Total: R$ {total:.2f}")
        print(f"  Novo estoque de '{nome_prod}': {estoque_atual + qtd}")

def compras_listar():
    print("\n  [ LISTA DE COMPRAS ]")
    separador("-")
    query = """
    SELECT c.id, f.nome, p.nome, c.quantidade, c.custo_unit, c.total
    FROM compras c
    JOIN fornecedores f ON c.fornecedor_id = f.id
    JOIN produtos p ON c.produto_id = p.id
    """
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        linhas = cursor.fetchall()

    if not linhas:
        print("  Nenhuma compra registrada.")
        return

    print(f"  {'ID':<4} {'Fornecedor':<20} {'Produto':<20} {'Qtd':>4} {'Custo':>9} {'Total':>10}")
    separador("-")
    for c in linhas:
        print(f"  {c[0]:<4} {c[1]:<20} {c[2]:<20} {c[3]:>4} R${c[4]:>7.2f} R${c[5]:>8.2f}")
    separador("-")

def menu_compras():
    while True:
        print("\n")
        separador()
        print("  MODULO: COMPRAS")
        separador()
        print("  1. Registrar compra\n  2. Listar todas\n  3. Sair")
        separador()
        opcao = input("  Escolha uma opcao: ").strip()

        if opcao == "1": compras_registrar()
        elif opcao == "2": compras_listar()
        elif opcao == "3": break
        else: print("  Opcao invalida. Tente novamente.")
        pausar()


# =============================================================================
#  MENU PRINCIPAL
# =============================================================================

def main():
    inicializar_banco()

    while True:
        print("\n")
        separador("=")
        print("        LOJA DE ROUPAS - SISTEMA DE GESTAO (SQLITE)")
        separador("=")
        print("  1. Clientes")
        print("  2. Fornecedores")
        print("  3. Produtos")
        print("  4. Vendas")
        print("  5. Compras")
        print("  6. Sair")
        separador("=")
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

if __name__ == "__main__":
    main()