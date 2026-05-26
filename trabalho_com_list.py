# =============================================================================
#  LOJA DE ROUPAS — CRUD COM LIST  |  RAD – Desenvolvimento Rápido em Python
# =============================================================================

# ── Armazenamento em memória ──────────────────────────────────────────────────
clientes     = []
fornecedores = []
produtos     = []
vendas       = []
compras      = []

# =============================================================================
#  UTILITÁRIOS
# =============================================================================

def proximo_id(lista):
    if not lista:
        return 1
    return max(item["id"] for item in lista) + 1


def buscar_por_id(lista, id_busca):
    for item in lista:
        if item["id"] == id_busca:
            return item
    return None


def ler_inteiro(prompt, minimo=None, maximo=None):
    """Lê um inteiro com validação. Retorna None se inválido."""
    try:
        valor = int(input(prompt).strip())
        if minimo is not None and valor < minimo:
            print(f"  Valor deve ser >= {minimo}.")
            return None
        if maximo is not None and valor > maximo:
            print(f"  Valor deve ser <= {maximo}.")
            return None
        return valor
    except ValueError:
        print("  Entrada inválida. Digite um número inteiro.")
        return None


def ler_float(prompt, minimo=0.0):
    """Lê um float com validação. Retorna None se inválido."""
    try:
        valor = float(input(prompt).strip().replace(",", "."))
        if valor < minimo:
            print(f"  Valor deve ser >= {minimo}.")
            return None
        return valor
    except ValueError:
        print("  Entrada inválida. Digite um número (ex: 19.90).")
        return None


def ler_texto(prompt, obrigatorio=True):
    """Lê texto com validação de campo obrigatório."""
    valor = input(prompt).strip()
    if obrigatorio and not valor:
        print("  Campo obrigatório. Não pode ser vazio.")
        return None
    return valor


def confirmar(mensagem="  Confirma? (s/n): "):
    return input(mensagem).strip().lower() == "s"


def separador(char="─", largura=60):
    print("  " + char * largura)


def menu_modulo(nome):
    print(f"\n{'='*62}")
    print(f"  MÓDULO: {nome.upper()}")
    print(f"{'='*62}")
    print("  1. Inserir")
    print("  2. Listar")
    print("  3. Consultar")
    print("  4. Alterar")
    print("  5. Excluir um item")
    print("  6. Excluir tudo")
    print("  7. Sair")
    print(f"{'='*62}")
    return input("  Opção: ").strip()


# =============================================================================
#  MÓDULO: CLIENTES
# =============================================================================

def clientes_inserir():
    print("\n  [ INSERIR CLIENTE ]")
    nome  = ler_texto("  Nome completo : ")
    if nome is None: return
    cpf   = ler_texto("  CPF           : ")
    if cpf is None: return
    fone  = ler_texto("  Telefone      : ", obrigatorio=False) or ""
    email = ler_texto("  E-mail        : ", obrigatorio=False) or ""

    clientes.append({
        "id": proximo_id(clientes),
        "nome": nome, "cpf": cpf,
        "telefone": fone, "email": email,
    })
    print(f"  ✔ Cliente '{nome}' cadastrado com ID {clientes[-1]['id']}.")


def clientes_listar():
    print("\n  [ LISTA DE CLIENTES ]")
    if not clientes:
        print("  Nenhum cliente cadastrado.")
        return
    separador()
    print(f"  {'ID':<4} {'Nome':<24} {'CPF':<14} {'Telefone':<14} {'E-mail'}")
    separador()
    for c in clientes:
        print(f"  {c['id']:<4} {c['nome']:<24} {c['cpf']:<14} {c['telefone']:<14} {c['email']}")
    separador()


def clientes_consultar():
    print("\n  [ CONSULTAR CLIENTE ]")
    id_ = ler_inteiro("  ID do cliente : ", minimo=1)
    if id_ is None: return
    c = buscar_por_id(clientes, id_)
    if not c:
        print("  Cliente não encontrado.")
        return
    separador()
    print(f"  ID       : {c['id']}")
    print(f"  Nome     : {c['nome']}")
    print(f"  CPF      : {c['cpf']}")
    print(f"  Telefone : {c['telefone']}")
    print(f"  E-mail   : {c['email']}")
    separador()


def clientes_alterar():
    print("\n  [ ALTERAR CLIENTE ]")
    id_ = ler_inteiro("  ID do cliente : ", minimo=1)
    if id_ is None: return
    c = buscar_por_id(clientes, id_)
    if not c:
        print("  Cliente não encontrado.")
        return
    print("  Deixe em branco para manter o valor atual.")
    nome  = input(f"  Nome [{c['nome']}]: ").strip()
    cpf   = input(f"  CPF  [{c['cpf']}]: ").strip()
    fone  = input(f"  Tel  [{c['telefone']}]: ").strip()
    email = input(f"  Mail [{c['email']}]: ").strip()
    if nome:  c["nome"]     = nome
    if cpf:   c["cpf"]      = cpf
    if fone:  c["telefone"] = fone
    if email: c["email"]    = email
    print("  ✔ Cliente atualizado.")


def clientes_excluir_item():
    print("\n  [ EXCLUIR CLIENTE ]")
    id_ = ler_inteiro("  ID do cliente : ", minimo=1)
    if id_ is None: return
    c = buscar_por_id(clientes, id_)
    if not c:
        print("  Cliente não encontrado.")
        return
    if confirmar(f"  Excluir '{c['nome']}'? (s/n): "):
        clientes.remove(c)
        print("  ✔ Cliente excluído.")
    else:
        print("  Operação cancelada.")


def clientes_excluir_tudo():
    print("\n  [ EXCLUIR TODOS OS CLIENTES ]")
    if not clientes:
        print("  Nenhum cliente cadastrado.")
        return
    if confirmar():
        clientes.clear()
        print("  ✔ Todos os clientes foram excluídos.")
    else:
        print("  Operação cancelada.")


def menu_clientes():
    while True:
        op = menu_modulo("Clientes")
        if   op == "1": clientes_inserir()
        elif op == "2": clientes_listar()
        elif op == "3": clientes_consultar()
        elif op == "4": clientes_alterar()
        elif op == "5": clientes_excluir_item()
        elif op == "6": clientes_excluir_tudo()
        elif op == "7": break
        else: print("  Opção inválida.")


# =============================================================================
#  MÓDULO: FORNECEDORES
# =============================================================================

def fornecedores_inserir():
    print("\n  [ INSERIR FORNECEDOR ]")
    nome  = ler_texto("  Razão Social  : ")
    if nome is None: return
    cnpj  = ler_texto("  CNPJ          : ")
    if cnpj is None: return
    fone  = ler_texto("  Telefone      : ", obrigatorio=False) or ""
    email = ler_texto("  E-mail        : ", obrigatorio=False) or ""

    fornecedores.append({
        "id": proximo_id(fornecedores),
        "nome": nome, "cnpj": cnpj,
        "telefone": fone, "email": email,
    })
    print(f"  ✔ Fornecedor '{nome}' cadastrado com ID {fornecedores[-1]['id']}.")


def fornecedores_listar():
    print("\n  [ LISTA DE FORNECEDORES ]")
    if not fornecedores:
        print("  Nenhum fornecedor cadastrado.")
        return
    separador()
    print(f"  {'ID':<4} {'Nome':<24} {'CNPJ':<18} {'Telefone':<14} {'E-mail'}")
    separador()
    for f in fornecedores:
        print(f"  {f['id']:<4} {f['nome']:<24} {f['cnpj']:<18} {f['telefone']:<14} {f['email']}")
    separador()


def fornecedores_consultar():
    print("\n  [ CONSULTAR FORNECEDOR ]")
    id_ = ler_inteiro("  ID do fornecedor : ", minimo=1)
    if id_ is None: return
    f = buscar_por_id(fornecedores, id_)
    if not f:
        print("  Fornecedor não encontrado.")
        return
    separador()
    print(f"  ID       : {f['id']}")
    print(f"  Nome     : {f['nome']}")
    print(f"  CNPJ     : {f['cnpj']}")
    print(f"  Telefone : {f['telefone']}")
    print(f"  E-mail   : {f['email']}")
    separador()


def fornecedores_alterar():
    print("\n  [ ALTERAR FORNECEDOR ]")
    id_ = ler_inteiro("  ID do fornecedor : ", minimo=1)
    if id_ is None: return
    f = buscar_por_id(fornecedores, id_)
    if not f:
        print("  Fornecedor não encontrado.")
        return
    print("  Deixe em branco para manter o valor atual.")
    nome  = input(f"  Nome [{f['nome']}]: ").strip()
    cnpj  = input(f"  CNPJ [{f['cnpj']}]: ").strip()
    fone  = input(f"  Tel  [{f['telefone']}]: ").strip()
    email = input(f"  Mail [{f['email']}]: ").strip()
    if nome:  f["nome"]     = nome
    if cnpj:  f["cnpj"]     = cnpj
    if fone:  f["telefone"] = fone
    if email: f["email"]    = email
    print("  ✔ Fornecedor atualizado.")


def fornecedores_excluir_item():
    print("\n  [ EXCLUIR FORNECEDOR ]")
    id_ = ler_inteiro("  ID do fornecedor : ", minimo=1)
    if id_ is None: return
    f = buscar_por_id(fornecedores, id_)
    if not f:
        print("  Fornecedor não encontrado.")
        return
    if confirmar(f"  Excluir '{f['nome']}'? (s/n): "):
        fornecedores.remove(f)
        print("  ✔ Fornecedor excluído.")
    else:
        print("  Operação cancelada.")


def fornecedores_excluir_tudo():
    print("\n  [ EXCLUIR TODOS OS FORNECEDORES ]")
    if not fornecedores:
        print("  Nenhum fornecedor cadastrado.")
        return
    if confirmar():
        fornecedores.clear()
        print("  ✔ Todos os fornecedores foram excluídos.")
    else:
        print("  Operação cancelada.")


def menu_fornecedores():
    while True:
        op = menu_modulo("Fornecedores")
        if   op == "1": fornecedores_inserir()
        elif op == "2": fornecedores_listar()
        elif op == "3": fornecedores_consultar()
        elif op == "4": fornecedores_alterar()
        elif op == "5": fornecedores_excluir_item()
        elif op == "6": fornecedores_excluir_tudo()
        elif op == "7": break
        else: print("  Opção inválida.")


# =============================================================================
#  MÓDULO: PRODUTOS
# =============================================================================

def produtos_inserir():
    print("\n  [ INSERIR PRODUTO ]")
    nome      = ler_texto("  Nome do produto : ")
    if nome is None: return
    categoria = ler_texto("  Categoria        : ", obrigatorio=False) or "Geral"
    preco     = ler_float("  Preço (R$)       : ", minimo=0.01)
    if preco is None: return
    estoque   = ler_inteiro("  Qtd em estoque  : ", minimo=0)
    if estoque is None: return

    produtos.append({
        "id": proximo_id(produtos),
        "nome": nome, "categoria": categoria,
        "preco": preco, "estoque": estoque,
    })
    print(f"  ✔ Produto '{nome}' cadastrado com ID {produtos[-1]['id']}.")


def produtos_listar():
    print("\n  [ LISTA DE PRODUTOS ]")
    if not produtos:
        print("  Nenhum produto cadastrado.")
        return
    separador()
    print(f"  {'ID':<4} {'Nome':<22} {'Categoria':<14} {'Preço':>9} {'Estoque':>8}")
    separador()
    for p in produtos:
        print(f"  {p['id']:<4} {p['nome']:<22} {p['categoria']:<14} "
              f"R${p['preco']:>7.2f} {p['estoque']:>8}")
    separador()


def produtos_consultar():
    print("\n  [ CONSULTAR PRODUTO ]")
    id_ = ler_inteiro("  ID do produto : ", minimo=1)
    if id_ is None: return
    p = buscar_por_id(produtos, id_)
    if not p:
        print("  Produto não encontrado.")
        return
    separador()
    print(f"  ID        : {p['id']}")
    print(f"  Nome      : {p['nome']}")
    print(f"  Categoria : {p['categoria']}")
    print(f"  Preço     : R$ {p['preco']:.2f}")
    print(f"  Estoque   : {p['estoque']} unidades")
    separador()


def produtos_alterar():
    print("\n  [ ALTERAR PRODUTO ]")
    id_ = ler_inteiro("  ID do produto : ", minimo=1)
    if id_ is None: return
    p = buscar_por_id(produtos, id_)
    if not p:
        print("  Produto não encontrado.")
        return
    print("  Deixe em branco para manter o valor atual.")
    nome      = input(f"  Nome      [{p['nome']}]: ").strip()
    categoria = input(f"  Categoria [{p['categoria']}]: ").strip()
    preco_str = input(f"  Preço     [{p['preco']:.2f}]: ").strip().replace(",", ".")
    est_str   = input(f"  Estoque   [{p['estoque']}]: ").strip()

    if nome:      p["nome"]      = nome
    if categoria: p["categoria"] = categoria
    if preco_str:
        try:
            v = float(preco_str)
            if v >= 0.01: p["preco"] = v
            else: print("  Preço inválido, mantido o anterior.")
        except ValueError:
            print("  Preço inválido, mantido o anterior.")
    if est_str:
        try:
            v = int(est_str)
            if v >= 0: p["estoque"] = v
            else: print("  Estoque inválido, mantido o anterior.")
        except ValueError:
            print("  Estoque inválido, mantido o anterior.")
    print("  ✔ Produto atualizado.")


def produtos_excluir_item():
    print("\n  [ EXCLUIR PRODUTO ]")
    id_ = ler_inteiro("  ID do produto : ", minimo=1)
    if id_ is None: return
    p = buscar_por_id(produtos, id_)
    if not p:
        print("  Produto não encontrado.")
        return
    if confirmar(f"  Excluir '{p['nome']}'? (s/n): "):
        produtos.remove(p)
        print("  ✔ Produto excluído.")
    else:
        print("  Operação cancelada.")


def produtos_excluir_tudo():
    print("\n  [ EXCLUIR TODOS OS PRODUTOS ]")
    if not produtos:
        print("  Nenhum produto cadastrado.")
        return
    if confirmar():
        produtos.clear()
        print("  ✔ Todos os produtos foram excluídos.")
    else:
        print("  Operação cancelada.")


def menu_produtos():
    while True:
        op = menu_modulo("Produtos")
        if   op == "1": produtos_inserir()
        elif op == "2": produtos_listar()
        elif op == "3": produtos_consultar()
        elif op == "4": produtos_alterar()
        elif op == "5": produtos_excluir_item()
        elif op == "6": produtos_excluir_tudo()
        elif op == "7": break
        else: print("  Opção inválida.")


# =============================================================================
#  MÓDULO: VENDAS
# =============================================================================

def vendas_inserir():
    print("\n  [ REGISTRAR VENDA ]")

    if not clientes:
        print("  Nenhum cliente cadastrado. Cadastre um cliente antes.")
        return
    if not produtos:
        print("  Nenhum produto cadastrado. Cadastre um produto antes.")
        return

    print("  — Clientes disponíveis:")
    for c in clientes:
        print(f"    [{c['id']}] {c['nome']}")
    id_cli = ler_inteiro("  ID do cliente  : ", minimo=1)
    if id_cli is None: return
    cli = buscar_por_id(clientes, id_cli)
    if not cli:
        print("  Cliente não encontrado.")
        return

    print("  — Produtos disponíveis:")
    for p in produtos:
        print(f"    [{p['id']}] {p['nome']} | R$ {p['preco']:.2f} | estoque: {p['estoque']}")
    id_prod = ler_inteiro("  ID do produto  : ", minimo=1)
    if id_prod is None: return
    prod = buscar_por_id(produtos, id_prod)
    if not prod:
        print("  Produto não encontrado.")
        return
    if prod["estoque"] == 0:
        print("  Produto sem estoque disponível.")
        return

    qtd = ler_inteiro(f"  Quantidade (máx {prod['estoque']}): ", minimo=1, maximo=prod["estoque"])
    if qtd is None: return

    prod["estoque"] -= qtd
    total = prod["preco"] * qtd

    vendas.append({
        "id":           proximo_id(vendas),
        "cliente_id":   cli["id"],
        "cliente_nome": cli["nome"],
        "produto_id":   prod["id"],
        "produto_nome": prod["nome"],
        "quantidade":   qtd,
        "preco_unit":   prod["preco"],
        "total":        total,
    })
    print(f"  ✔ Venda ID {vendas[-1]['id']} registrada. Total: R$ {total:.2f} | "
          f"Novo estoque de '{prod['nome']}': {prod['estoque']}")


def vendas_listar():
    print("\n  [ LISTA DE VENDAS ]")
    if not vendas:
        print("  Nenhuma venda registrada.")
        return
    separador()
    print(f"  {'ID':<4} {'Cliente':<20} {'Produto':<20} {'Qtd':>4} {'Unit':>9} {'Total':>10}")
    separador()
    for v in vendas:
        print(f"  {v['id']:<4} {v['cliente_nome']:<20} {v['produto_nome']:<20} "
              f"{v['quantidade']:>4} R${v['preco_unit']:>7.2f} R${v['total']:>8.2f}")
    separador()


def vendas_consultar():
    print("\n  [ CONSULTAR VENDA ]")
    id_ = ler_inteiro("  ID da venda : ", minimo=1)
    if id_ is None: return
    v = buscar_por_id(vendas, id_)
    if not v:
        print("  Venda não encontrada.")
        return
    separador()
    print(f"  ID           : {v['id']}")
    print(f"  Cliente      : {v['cliente_nome']} (ID {v['cliente_id']})")
    print(f"  Produto      : {v['produto_nome']} (ID {v['produto_id']})")
    print(f"  Quantidade   : {v['quantidade']}")
    print(f"  Preço unit.  : R$ {v['preco_unit']:.2f}")
    print(f"  Total        : R$ {v['total']:.2f}")
    separador()


def vendas_alterar():
    print("\n  [ ALTERAR VENDA ]")
    id_ = ler_inteiro("  ID da venda : ", minimo=1)
    if id_ is None: return
    v = buscar_por_id(vendas, id_)
    if not v:
        print("  Venda não encontrada.")
        return

    prod = buscar_por_id(produtos, v["produto_id"])
    estoque_disponivel = prod["estoque"] + v["quantidade"] if prod else v["quantidade"]

    print(f"  Quantidade atual: {v['quantidade']} | "
          f"Máximo possível: {estoque_disponivel}")
    qtd = ler_inteiro("  Nova quantidade (0 = manter): ", minimo=0, maximo=estoque_disponivel)
    if qtd is None: return

    if qtd == 0:
        print("  Nenhuma alteração realizada.")
        return

    if prod:
        prod["estoque"] = estoque_disponivel - qtd

    v["quantidade"] = qtd
    v["total"]      = v["preco_unit"] * qtd
    print(f"  ✔ Venda atualizada. Novo total: R$ {v['total']:.2f}")


def vendas_excluir_item():
    print("\n  [ EXCLUIR VENDA ]")
    id_ = ler_inteiro("  ID da venda : ", minimo=1)
    if id_ is None: return
    v = buscar_por_id(vendas, id_)
    if not v:
        print("  Venda não encontrada.")
        return
    if confirmar(f"  Excluir venda ID {v['id']}? Estoque será restaurado. (s/n): "):
        prod = buscar_por_id(produtos, v["produto_id"])
        if prod:
            prod["estoque"] += v["quantidade"]
        vendas.remove(v)
        print("  ✔ Venda excluída e estoque restaurado.")
    else:
        print("  Operação cancelada.")


def vendas_excluir_tudo():
    print("\n  [ EXCLUIR TODAS AS VENDAS ]")
    if not vendas:
        print("  Nenhuma venda registrada.")
        return
    if confirmar("  Confirma? Estoques serão restaurados. (s/n): "):
        for v in vendas:
            prod = buscar_por_id(produtos, v["produto_id"])
            if prod:
                prod["estoque"] += v["quantidade"]
        vendas.clear()
        print("  ✔ Todas as vendas excluídas e estoques restaurados.")
    else:
        print("  Operação cancelada.")


def menu_vendas():
    while True:
        op = menu_modulo("Vendas")
        if   op == "1": vendas_inserir()
        elif op == "2": vendas_listar()
        elif op == "3": vendas_consultar()
        elif op == "4": vendas_alterar()
        elif op == "5": vendas_excluir_item()
        elif op == "6": vendas_excluir_tudo()
        elif op == "7": break
        else: print("  Opção inválida.")


# =============================================================================
#  MÓDULO: COMPRAS
# =============================================================================

def compras_inserir():
    print("\n  [ REGISTRAR COMPRA ]")

    if not fornecedores:
        print("  Nenhum fornecedor cadastrado. Cadastre um fornecedor antes.")
        return
    if not produtos:
        print("  Nenhum produto cadastrado. Cadastre um produto antes.")
        return

    print("  — Fornecedores disponíveis:")
    for f in fornecedores:
        print(f"    [{f['id']}] {f['nome']}")
    id_forn = ler_inteiro("  ID do fornecedor : ", minimo=1)
    if id_forn is None: return
    forn = buscar_por_id(fornecedores, id_forn)
    if not forn:
        print("  Fornecedor não encontrado.")
        return

    print("  — Produtos disponíveis:")
    for p in produtos:
        print(f"    [{p['id']}] {p['nome']} | estoque atual: {p['estoque']}")
    id_prod = ler_inteiro("  ID do produto    : ", minimo=1)
    if id_prod is None: return
    prod = buscar_por_id(produtos, id_prod)
    if not prod:
        print("  Produto não encontrado.")
        return

    qtd = ler_inteiro("  Quantidade comprada : ", minimo=1)
    if qtd is None: return
    custo = ler_float("  Custo unitário (R$) : ", minimo=0.01)
    if custo is None: return

    prod["estoque"] += qtd
    total = custo * qtd

    compras.append({
        "id":              proximo_id(compras),
        "fornecedor_id":   forn["id"],
        "fornecedor_nome": forn["nome"],
        "produto_id":      prod["id"],
        "produto_nome":    prod["nome"],
        "quantidade":      qtd,
        "custo_unit":      custo,
        "total":           total,
    })
    print(f"  ✔ Compra ID {compras[-1]['id']} registrada. Total: R$ {total:.2f} | "
          f"Novo estoque de '{prod['nome']}': {prod['estoque']}")


def compras_listar():
    print("\n  [ LISTA DE COMPRAS ]")
    if not compras:
        print("  Nenhuma compra registrada.")
        return
    separador()
    print(f"  {'ID':<4} {'Fornecedor':<20} {'Produto':<20} {'Qtd':>4} {'Custo':>9} {'Total':>10}")
    separador()
    for c in compras:
        print(f"  {c['id']:<4} {c['fornecedor_nome']:<20} {c['produto_nome']:<20} "
              f"{c['quantidade']:>4} R${c['custo_unit']:>7.2f} R${c['total']:>8.2f}")
    separador()


def compras_consultar():
    print("\n  [ CONSULTAR COMPRA ]")
    id_ = ler_inteiro("  ID da compra : ", minimo=1)
    if id_ is None: return
    c = buscar_por_id(compras, id_)
    if not c:
        print("  Compra não encontrada.")
        return
    separador()
    print(f"  ID             : {c['id']}")
    print(f"  Fornecedor     : {c['fornecedor_nome']} (ID {c['fornecedor_id']})")
    print(f"  Produto        : {c['produto_nome']} (ID {c['produto_id']})")
    print(f"  Quantidade     : {c['quantidade']}")
    print(f"  Custo unit.    : R$ {c['custo_unit']:.2f}")
    print(f"  Total          : R$ {c['total']:.2f}")
    separador()


def compras_alterar():
    print("\n  [ ALTERAR COMPRA ]")
    id_ = ler_inteiro("  ID da compra : ", minimo=1)
    if id_ is None: return
    c = buscar_por_id(compras, id_)
    if not c:
        print("  Compra não encontrada.")
        return

    prod = buscar_por_id(produtos, c["produto_id"])

    qtd_str   = input(f"  Nova quantidade [{c['quantidade']}] (Enter = manter): ").strip()
    custo_str = input(f"  Novo custo unit [{c['custo_unit']:.2f}] (Enter = manter): ").strip().replace(",", ".")

    nova_qtd   = c["quantidade"]
    novo_custo = c["custo_unit"]

    if qtd_str:
        try:
            v = int(qtd_str)
            if v >= 1:
                if prod:
                    prod["estoque"] = prod["estoque"] - c["quantidade"] + v
                nova_qtd = v
            else:
                print("  Quantidade inválida, mantida a anterior.")
        except ValueError:
            print("  Quantidade inválida, mantida a anterior.")

    if custo_str:
        try:
            v = float(custo_str)
            if v >= 0.01: novo_custo = v
            else: print("  Custo inválido, mantido o anterior.")
        except ValueError:
            print("  Custo inválido, mantido o anterior.")

    c["quantidade"] = nova_qtd
    c["custo_unit"] = novo_custo
    c["total"]      = nova_qtd * novo_custo
    print(f"  ✔ Compra atualizada. Novo total: R$ {c['total']:.2f}")


def compras_excluir_item():
    print("\n  [ EXCLUIR COMPRA ]")
    id_ = ler_inteiro("  ID da compra : ", minimo=1)
    if id_ is None: return
    c = buscar_por_id(compras, id_)
    if not c:
        print("  Compra não encontrada.")
        return
    if confirmar(f"  Excluir compra ID {c['id']}? Estoque será revertido. (s/n): "):
        prod = buscar_por_id(produtos, c["produto_id"])
        if prod:
            prod["estoque"] -= c["quantidade"]
            if prod["estoque"] < 0:
                prod["estoque"] = 0
        compras.remove(c)
        print("  ✔ Compra excluída e estoque ajustado.")
    else:
        print("  Operação cancelada.")


def compras_excluir_tudo():
    print("\n  [ EXCLUIR TODAS AS COMPRAS ]")
    if not compras:
        print("  Nenhuma compra registrada.")
        return
    if confirmar("  Confirma? Estoques serão revertidos. (s/n): "):
        for c in compras:
            prod = buscar_por_id(produtos, c["produto_id"])
            if prod:
                prod["estoque"] -= c["quantidade"]
                if prod["estoque"] < 0:
                    prod["estoque"] = 0
        compras.clear()
        print("  ✔ Todas as compras excluídas e estoques ajustados.")
    else:
        print("  Operação cancelada.")


def menu_compras():
    while True:
        op = menu_modulo("Compras")
        if   op == "1": compras_inserir()
        elif op == "2": compras_listar()
        elif op == "3": compras_consultar()
        elif op == "4": compras_alterar()
        elif op == "5": compras_excluir_item()
        elif op == "6": compras_excluir_tudo()
        elif op == "7": break
        else: print("  Opção inválida.")


# =============================================================================
#  MENU PRINCIPAL
# =============================================================================

def menu_principal():
    while True:
        print("\n" + "="*62)
        print("        LOJA DE ROUPAS — SISTEMA DE GESTÃO")
        print("="*62)
        print("  1. Clientes")
        print("  2. Fornecedores")
        print("  3. Produtos")
        print("  4. Vendas")
        print("  5. Compras")
        print("  6. Sair")
        print("="*62)
        op = input("  Opção: ").strip()

        if   op == "1": menu_clientes()
        elif op == "2": menu_fornecedores()
        elif op == "3": menu_produtos()
        elif op == "4": menu_vendas()
        elif op == "5": menu_compras()
        elif op == "6":
            print("\n  Encerrando o sistema. Até logo!\n")
            break
        else:
            print("  Opção inválida.")


# =============================================================================
#  INICIALIZAÇÃO
# =============================================================================

if __name__ == "__main__":
    menu_principal()