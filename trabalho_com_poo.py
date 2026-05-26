# =============================================================================
#  LOJA DE ROUPAS — CRUD COM POO  |  RAD – Desenvolvimento Rápido em Python
# =============================================================================

# =============================================================================
#  CLASSES DE DADOS (MODELOS)
# =============================================================================

class Cliente:
    def __init__(self, id_cliente, nome, cpf, telefone="", email=""):
        self.id = id_cliente
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self.email = email

    def atualizar(self, nome, cpf, telefone, email):
        if nome:  self.nome = nome
        if cpf:   self.cpf = cpf
        if telefone: self.telefone = telefone
        if email: self.email = email

    def mostrar_detalhes(self):
        print(f"  ID       : {self.id}")
        print(f"  Nome     : {self.nome}")
        print(f"  CPF      : {self.cpf}")
        print(f"  Telefone : {self.telefone}")
        print(f"  E-mail   : {self.email}")

    def __str__(self):
        return f"  {self.id:<4} {self.nome:<24} {self.cpf:<14} {self.telefone:<14} {self.email}"


class Fornecedor:
    def __init__(self, id_forn, nome, cnpj, telefone="", email=""):
        self.id = id_forn
        self.nome = nome
        self.cnpj = cnpj
        self.telefone = telefone
        self.email = email

    def atualizar(self, nome, cnpj, telefone, email):
        if nome:  self.nome = nome
        if cnpj:  self.cnpj = cnpj
        if telefone: self.telefone = telefone
        if email: self.email = email

    def mostrar_detalhes(self):
        print(f"  ID       : {self.id}")
        print(f"  Nome     : {self.nome}")
        print(f"  CNPJ     : {self.cnpj}")
        print(f"  Telefone : {self.telefone}")
        print(f"  E-mail   : {self.email}")

    def __str__(self):
        return f"  {self.id:<4} {self.nome:<24} {self.cnpj:<18} {self.telefone:<14} {self.email}"


class Produto:
    def __init__(self, id_prod, nome, categoria, preco, estoque):
        self.id = id_prod
        self.nome = nome
        self.categoria = categoria
        self.preco = preco
        self.estoque = estoque

    def alterar_estoque(self, quantidade):
        self.estoque += quantidade
        if self.estoque < 0:
            self.estoque = 0

    def mostrar_detalhes(self):
        print(f"  ID        : {self.id}")
        print(f"  Nome      : {self.nome}")
        print(f"  Categoria : {self.categoria}")
        print(f"  Preço     : R$ {self.preco:.2f}")
        print(f"  Estoque   : {self.estoque} unidades")

    def __str__(self):
        return f"  {self.id:<4} {self.nome:<22} {self.categoria:<14} R${self.preco:>7.2f} {self.estoque:>8}"


class Venda:
    def __init__(self, id_venda, cliente, produto, quantidade):
        self.id = id_venda
        self.cliente = cliente
        self.produto = produto
        self.quantidade = quantidade
        self.preco_unit = produto.preco
        self.total = self.preco_unit * quantidade
        self.produto.alterar_estoque(-quantidade)

    def atualizar_quantidade(self, nova_quantidade):
        diferenca = nova_quantidade - self.quantidade
        self.produto.alterar_estoque(-diferenca)
        self.quantidade = nova_quantidade
        self.total = self.preco_unit * nova_quantidade

    def estornar(self):
        self.produto.alterar_estoque(self.quantidade)

    def mostrar_detalhes(self):
        print(f"  ID           : {self.id}")
        print(f"  Cliente      : {self.cliente.nome} (ID {self.cliente.id})")
        print(f"  Produto      : {self.produto.nome} (ID {self.produto.id})")
        print(f"  Quantidade   : {self.quantidade}")
        print(f"  Preço unit.  : R$ {self.preco_unit:.2f}")
        print(f"  Total        : R$ {self.total:.2f}")

    def __str__(self):
        return f"  {self.id:<4} {self.cliente.nome:<20} {self.produto.nome:<20} {self.quantidade:>4} R${self.preco_unit:>7.2f} R${self.total:>8.2f}"


class Compra:
    def __init__(self, id_compra, fornecedor, produto, quantidade, custo_unit):
        self.id = id_compra
        self.fornecedor = fornecedor
        self.produto = produto
        self.quantidade = quantidade
        self.custo_unit = custo_unit
        self.total = custo_unit * quantidade
        self.produto.alterar_estoque(quantidade)

    def atualizar(self, nova_quantidade, novo_custo):
        diferenca_qtd = nova_quantidade - self.quantidade
        self.produto.alterar_estoque(diferenca_qtd)
        self.quantidade = nova_quantidade
        self.custo_unit = novo_custo
        self.total = nova_quantidade * novo_custo

    def estornar(self):
        self.produto.alterar_estoque(-self.quantidade)

    def mostrar_detalhes(self):
        print(f"  ID             : {self.id}")
        print(f"  Fornecedor     : {self.fornecedor.nome} (ID {self.fornecedor.id})")
        print(f"  Produto        : {self.produto.nome} (ID {self.produto.id})")
        print(f"  Quantidade     : {self.quantidade}")
        print(f"  Custo unit.    : R$ {self.custo_unit:.2f}")
        print(f"  Total          : R$ {self.total:.2f}")

    def __str__(self):
        return f"  {self.id:<4} {self.fornecedor.nome:<20} {self.produto.nome:<20} {self.quantidade:>4} R${self.custo_unit:>7.2f} R${self.total:>8.2f}"


# =============================================================================
#  CLASSE DE UTILIDADES
# =============================================================================

class Utils:
    @staticmethod
    def proximo_id(lista):
        return 1 if not lista else max(item.id for item in lista) + 1

    @staticmethod
    def buscar_por_id(lista, id_busca):
        for item in lista:
            if item.id == id_busca:
                return item
        return None

    @staticmethod
    def ler_inteiro(prompt, minimo=None, maximo=None):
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

    @staticmethod
    def ler_float(prompt, minimo=0.0):
        try:
            valor = float(input(prompt).strip().replace(",", "."))
            if valor < minimo:
                print(f"  Valor deve ser >= {minimo}.")
                return None
            return valor
        except ValueError:
            print("  Entrada inválida. Digite um número (ex: 19.90).")
            return None

    @staticmethod
    def ler_texto(prompt, obrigatorio=True):
        valor = input(prompt).strip()
        if obrigatorio and not valor:
            print("  Campo obrigatório. Não pode ser vazio.")
            return None
        return valor

    @staticmethod
    def confirmar(mensagem="  Confirma? (s/n): "):
        return input(mensagem).strip().lower() == "s"

    @staticmethod
    def separador(char="─", largura=60):
        print("  " + char * largura)

    @staticmethod
    def menu_modulo(nome):
        print(f"\n{'='*62}")
        print(f"  MÓDULO: {nome.upper()}")
        print(f"{'='*62}")
        print("  1. Inserir\n  2. Listar\n  3. Consultar\n  4. Alterar\n  5. Excluir\n  6. Excluir tudo\n  7. Sair")
        print(f"{'='*62}")
        return input("  Opção: ").strip()


# =============================================================================
#  CLASSE PRINCIPAL DO SISTEMA
# =============================================================================

class Loja:
    def __init__(self):
        self.clientes = []
        self.fornecedores = []
        self.produtos = []
        self.vendas = []
        self.compras = []

    # ==================== MÓDULO CLIENTES ====================
    def modulo_clientes(self):
        while True:
            op = Utils.menu_modulo("Clientes")
            if op == "1":
                print("\n  [ INSERIR CLIENTE ]")
                nome = Utils.ler_texto("  Nome completo : ")
                if not nome: continue
                cpf = Utils.ler_texto("  CPF           : ")
                if not cpf: continue
                fone = Utils.ler_texto("  Telefone      : ", False) or ""
                email = Utils.ler_texto("  E-mail        : ", False) or ""
                
                c = Cliente(Utils.proximo_id(self.clientes), nome, cpf, fone, email)
                self.clientes.append(c)
                print(f"  ✔ Cliente '{nome}' cadastrado com ID {c.id}.")

            elif op == "2":
                print("\n  [ LISTA DE CLIENTES ]")
                if not self.clientes: print("  Nenhum cliente cadastrado."); continue
                Utils.separador()
                print(f"  {'ID':<4} {'Nome':<24} {'CPF':<14} {'Telefone':<14} {'E-mail'}")
                Utils.separador()
                for c in self.clientes: print(c)
                Utils.separador()

            elif op == "3":
                id_ = Utils.ler_inteiro("\n  [ CONSULTAR CLIENTE ]\n  ID do cliente : ", 1)
                c = Utils.buscar_por_id(self.clientes, id_) if id_ else None
                if c: Utils.separador(); c.mostrar_detalhes(); Utils.separador()
                elif id_: print("  Cliente não encontrado.")

            elif op == "4":
                id_ = Utils.ler_inteiro("\n  [ ALTERAR CLIENTE ]\n  ID do cliente : ", 1)
                c = Utils.buscar_por_id(self.clientes, id_) if id_ else None
                if c:
                    print("  Deixe em branco para manter o valor atual.")
                    c.atualizar(
                        input(f"  Nome [{c.nome}]: ").strip(),
                        input(f"  CPF  [{c.cpf}]: ").strip(),
                        input(f"  Tel  [{c.telefone}]: ").strip(),
                        input(f"  Mail [{c.email}]: ").strip()
                    )
                    print("  ✔ Cliente atualizado.")
                elif id_: print("  Cliente não encontrado.")

            elif op == "5":
                id_ = Utils.ler_inteiro("\n  [ EXCLUIR CLIENTE ]\n  ID do cliente : ", 1)
                c = Utils.buscar_por_id(self.clientes, id_) if id_ else None
                if c and Utils.confirmar(f"  Excluir '{c.nome}'? (s/n): "):
                    self.clientes.remove(c)
                    print("  ✔ Cliente excluído.")
                elif id_ and not c: print("  Cliente não encontrado.")

            elif op == "6":
                if self.clientes and Utils.confirmar("\n  [ EXCLUIR TODOS ] Confirma? (s/n): "):
                    self.clientes.clear()
                    print("  ✔ Todos os clientes excluídos.")

            elif op == "7": break
            else: print("  Opção inválida.")

    # ==================== MÓDULO FORNECEDORES ====================
    def modulo_fornecedores(self):
        while True:
            op = Utils.menu_modulo("Fornecedores")
            if op == "1":
                print("\n  [ INSERIR FORNECEDOR ]")
                nome = Utils.ler_texto("  Razão Social  : ")
                if not nome: continue
                cnpj = Utils.ler_texto("  CNPJ          : ")
                if not cnpj: continue
                fone = Utils.ler_texto("  Telefone      : ", False) or ""
                email = Utils.ler_texto("  E-mail        : ", False) or ""
                
                f = Fornecedor(Utils.proximo_id(self.fornecedores), nome, cnpj, fone, email)
                self.fornecedores.append(f)
                print(f"  ✔ Fornecedor '{nome}' cadastrado com ID {f.id}.")

            elif op == "2":
                print("\n  [ LISTA DE FORNECEDORES ]")
                if not self.fornecedores: print("  Nenhum fornecedor cadastrado."); continue
                Utils.separador()
                print(f"  {'ID':<4} {'Nome':<24} {'CNPJ':<18} {'Telefone':<14} {'E-mail'}")
                Utils.separador()
                for f in self.fornecedores: print(f)
                Utils.separador()

            elif op == "3":
                id_ = Utils.ler_inteiro("\n  [ CONSULTAR FORNECEDOR ]\n  ID do fornecedor : ", 1)
                f = Utils.buscar_por_id(self.fornecedores, id_) if id_ else None
                if f: Utils.separador(); f.mostrar_detalhes(); Utils.separador()
                elif id_: print("  Fornecedor não encontrado.")

            elif op == "4":
                id_ = Utils.ler_inteiro("\n  [ ALTERAR FORNECEDOR ]\n  ID do fornecedor : ", 1)
                f = Utils.buscar_por_id(self.fornecedores, id_) if id_ else None
                if f:
                    print("  Deixe em branco para manter o valor atual.")
                    f.atualizar(
                        input(f"  Nome [{f.nome}]: ").strip(),
                        input(f"  CNPJ [{f.cnpj}]: ").strip(),
                        input(f"  Tel  [{f.telefone}]: ").strip(),
                        input(f"  Mail [{f.email}]: ").strip()
                    )
                    print("  ✔ Fornecedor atualizado.")
                elif id_: print("  Fornecedor não encontrado.")

            elif op == "5":
                id_ = Utils.ler_inteiro("\n  [ EXCLUIR FORNECEDOR ]\n  ID do fornecedor : ", 1)
                f = Utils.buscar_por_id(self.fornecedores, id_) if id_ else None
                if f and Utils.confirmar(f"  Excluir '{f.nome}'? (s/n): "):
                    self.fornecedores.remove(f)
                    print("  ✔ Fornecedor excluído.")
                elif id_ and not f: print("  Fornecedor não encontrado.")

            elif op == "6":
                if self.fornecedores and Utils.confirmar("\n  [ EXCLUIR TODOS ] Confirma? (s/n): "):
                    self.fornecedores.clear()
                    print("  ✔ Todos os fornecedores excluídos.")

            elif op == "7": break
            else: print("  Opção inválida.")

    # ==================== MÓDULO PRODUTOS ====================
    def modulo_produtos(self):
        while True:
            op = Utils.menu_modulo("Produtos")
            if op == "1":
                print("\n  [ INSERIR PRODUTO ]")
                nome = Utils.ler_texto("  Nome do produto : ")
                if not nome: continue
                categoria = Utils.ler_texto("  Categoria       : ", False) or "Geral"
                preco = Utils.ler_float("  Preço (R$)      : ", 0.01)
                if preco is None: continue
                estoque = Utils.ler_inteiro("  Qtd em estoque  : ", 0)
                if estoque is None: continue
                
                p = Produto(Utils.proximo_id(self.produtos), nome, categoria, preco, estoque)
                self.produtos.append(p)
                print(f"  ✔ Produto '{nome}' cadastrado com ID {p.id}.")

            elif op == "2":
                print("\n  [ LISTA DE PRODUTOS ]")
                if not self.produtos: print("  Nenhum produto cadastrado."); continue
                Utils.separador()
                print(f"  {'ID':<4} {'Nome':<22} {'Categoria':<14} {'Preço':>9} {'Estoque':>8}")
                Utils.separador()
                for p in self.produtos: print(p)
                Utils.separador()

            elif op == "3":
                id_ = Utils.ler_inteiro("\n  [ CONSULTAR PRODUTO ]\n  ID do produto : ", 1)
                p = Utils.buscar_por_id(self.produtos, id_) if id_ else None
                if p: Utils.separador(); p.mostrar_detalhes(); Utils.separador()
                elif id_: print("  Produto não encontrado.")

            elif op == "4":
                id_ = Utils.ler_inteiro("\n  [ ALTERAR PRODUTO ]\n  ID do produto : ", 1)
                p = Utils.buscar_por_id(self.produtos, id_) if id_ else None
                if p:
                    print("  Deixe em branco para manter o valor atual.")
                    nome = input(f"  Nome      [{p.nome}]: ").strip()
                    cat = input(f"  Categoria [{p.categoria}]: ").strip()
                    if nome: p.nome = nome
                    if cat: p.categoria = cat
                    
                    prc = input(f"  Preço     [{p.preco:.2f}]: ").strip().replace(",", ".")
                    if prc:
                        try: p.preco = max(0.01, float(prc))
                        except ValueError: print("  Preço inválido, mantido o anterior.")
                        
                    est = input(f"  Estoque   [{p.estoque}]: ").strip()
                    if est:
                        try: p.estoque = max(0, int(est))
                        except ValueError: print("  Estoque inválido, mantido o anterior.")
                    print("  ✔ Produto atualizado.")
                elif id_: print("  Produto não encontrado.")

            elif op == "5":
                id_ = Utils.ler_inteiro("\n  [ EXCLUIR PRODUTO ]\n  ID do produto : ", 1)
                p = Utils.buscar_por_id(self.produtos, id_) if id_ else None
                if p and Utils.confirmar(f"  Excluir '{p.nome}'? (s/n): "):
                    self.produtos.remove(p)
                    print("  ✔ Produto excluído.")
                elif id_ and not p: print("  Produto não encontrado.")

            elif op == "6":
                if self.produtos and Utils.confirmar("\n  [ EXCLUIR TODOS ] Confirma? (s/n): "):
                    self.produtos.clear()
                    print("  ✔ Todos os produtos excluídos.")

            elif op == "7": break
            else: print("  Opção inválida.")

    # ==================== MÓDULO VENDAS ====================
    def modulo_vendas(self):
        while True:
            op = Utils.menu_modulo("Vendas")
            if op == "1":
                print("\n  [ REGISTRAR VENDA ]")
                if not self.clientes or not self.produtos:
                    print("  Cadastre pelo menos 1 cliente e 1 produto antes.")
                    continue

                for c in self.clientes: print(f"    [{c.id}] {c.nome}")
                cli = Utils.buscar_por_id(self.clientes, Utils.ler_inteiro("  ID do cliente  : ", 1))
                if not cli: print("  Cliente não encontrado."); continue

                for p in self.produtos: print(f"    [{p.id}] {p.nome} | R$ {p.preco:.2f} | est: {p.estoque}")
                prod = Utils.buscar_por_id(self.produtos, Utils.ler_inteiro("  ID do produto  : ", 1))
                if not prod or prod.estoque == 0: print("  Produto inválido ou sem estoque."); continue

                qtd = Utils.ler_inteiro(f"  Quantidade (máx {prod.estoque}): ", 1, prod.estoque)
                if not qtd: continue

                v = Venda(Utils.proximo_id(self.vendas), cli, prod, qtd)
                self.vendas.append(v)
                print(f"  ✔ Venda ID {v.id} registrada. Total: R$ {v.total:.2f}")

            elif op == "2":
                print("\n  [ LISTA DE VENDAS ]")
                if not self.vendas: print("  Nenhuma venda registrada."); continue
                Utils.separador()
                print(f"  {'ID':<4} {'Cliente':<20} {'Produto':<20} {'Qtd':>4} {'Unit':>9} {'Total':>10}")
                Utils.separador()
                for v in self.vendas: print(v)
                Utils.separador()

            elif op == "3":
                id_ = Utils.ler_inteiro("\n  [ CONSULTAR VENDA ]\n  ID da venda : ", 1)
                v = Utils.buscar_por_id(self.vendas, id_) if id_ else None
                if v: Utils.separador(); v.mostrar_detalhes(); Utils.separador()
                elif id_: print("  Venda não encontrada.")

            elif op == "4":
                id_ = Utils.ler_inteiro("\n  [ ALTERAR VENDA ]\n  ID da venda : ", 1)
                v = Utils.buscar_por_id(self.vendas, id_) if id_ else None
                if v:
                    max_possivel = v.produto.estoque + v.quantidade
                    qtd = Utils.ler_inteiro(f"  Nova qtd (atual: {v.quantidade} | máx: {max_possivel}) (0 = cancelar): ", 0, max_possivel)
                    if qtd:
                        v.atualizar_quantidade(qtd)
                        print(f"  ✔ Venda atualizada. Novo total: R$ {v.total:.2f}")
                elif id_: print("  Venda não encontrada.")

            elif op == "5":
                id_ = Utils.ler_inteiro("\n  [ EXCLUIR VENDA ]\n  ID da venda : ", 1)
                v = Utils.buscar_por_id(self.vendas, id_) if id_ else None
                if v and Utils.confirmar("  Excluir e restaurar estoque? (s/n): "):
                    v.estornar()
                    self.vendas.remove(v)
                    print("  ✔ Venda excluída e estoque restaurado.")
                elif id_ and not v: print("  Venda não encontrada.")

            elif op == "6":
                if self.vendas and Utils.confirmar("\n  [ EXCLUIR TODAS ] Estoques serão restaurados. Confirma? (s/n): "):
                    for v in self.vendas: v.estornar()
                    self.vendas.clear()
                    print("  ✔ Todas as vendas excluídas e estoques restaurados.")

            elif op == "7": break
            else: print("  Opção inválida.")

    # ==================== MÓDULO COMPRAS ====================
    def modulo_compras(self):
        while True:
            op = Utils.menu_modulo("Compras")
            if op == "1":
                print("\n  [ REGISTRAR COMPRA ]")
                if not self.fornecedores or not self.produtos:
                    print("  Cadastre pelo menos 1 fornecedor e 1 produto antes.")
                    continue

                for f in self.fornecedores: print(f"    [{f.id}] {f.nome}")
                forn = Utils.buscar_por_id(self.fornecedores, Utils.ler_inteiro("  ID do fornecedor : ", 1))
                if not forn: print("  Fornecedor não encontrado."); continue

                for p in self.produtos: print(f"    [{p.id}] {p.nome} | estoque atual: {p.estoque}")
                prod = Utils.buscar_por_id(self.produtos, Utils.ler_inteiro("  ID do produto    : ", 1))
                if not prod: print("  Produto não encontrado."); continue

                qtd = Utils.ler_inteiro("  Quantidade comprada : ", 1)
                if not qtd: continue
                custo = Utils.ler_float("  Custo unitário (R$) : ", 0.01)
                if not custo: continue

                c = Compra(Utils.proximo_id(self.compras), forn, prod, qtd, custo)
                self.compras.append(c)
                print(f"  ✔ Compra ID {c.id} registrada. Total: R$ {c.total:.2f}")

            elif op == "2":
                print("\n  [ LISTA DE COMPRAS ]")
                if not self.compras: print("  Nenhuma compra registrada."); continue
                Utils.separador()
                print(f"  {'ID':<4} {'Fornecedor':<20} {'Produto':<20} {'Qtd':>4} {'Custo':>9} {'Total':>10}")
                Utils.separador()
                for c in self.compras: print(c)
                Utils.separador()

            elif op == "3":
                id_ = Utils.ler_inteiro("\n  [ CONSULTAR COMPRA ]\n  ID da compra : ", 1)
                c = Utils.buscar_por_id(self.compras, id_) if id_ else None
                if c: Utils.separador(); c.mostrar_detalhes(); Utils.separador()
                elif id_: print("  Compra não encontrada.")

            elif op == "4":
                id_ = Utils.ler_inteiro("\n  [ ALTERAR COMPRA ]\n  ID da compra : ", 1)
                c = Utils.buscar_por_id(self.compras, id_) if id_ else None
                if c:
                    qtd_str = input(f"  Nova quantidade [{c.quantidade}] (Enter = manter): ").strip()
                    custo_str = input(f"  Novo custo unit [{c.custo_unit:.2f}] (Enter = manter): ").strip().replace(",", ".")

                    nova_qtd = c.quantidade
                    novo_custo = c.custo_unit

                    if qtd_str:
                        try:
                            v_qtd = int(qtd_str)
                            if v_qtd >= 1: nova_qtd = v_qtd
                            else: print("  Quantidade inválida.")
                        except ValueError: print("  Quantidade inválida.")

                    if custo_str:
                        try:
                            v_custo = float(custo_str)
                            if v_custo >= 0.01: novo_custo = v_custo
                            else: print("  Custo inválido.")
                        except ValueError: print("  Custo inválido.")

                    c.atualizar(nova_qtd, novo_custo)
                    print(f"  ✔ Compra atualizada. Novo total: R$ {c.total:.2f}")
                elif id_: print("  Compra não encontrada.")

            elif op == "5":
                id_ = Utils.ler_inteiro("\n  [ EXCLUIR COMPRA ]\n  ID da compra : ", 1)
                c = Utils.buscar_por_id(self.compras, id_) if id_ else None
                if c and Utils.confirmar("  Excluir e reverter estoque? (s/n): "):
                    c.estornar()
                    self.compras.remove(c)
                    print("  ✔ Compra excluída e estoque ajustado.")
                elif id_ and not c: print("  Compra não encontrada.")

            elif op == "6":
                if self.compras and Utils.confirmar("\n  [ EXCLUIR TODAS ] Estoques serão revertidos. Confirma? (s/n): "):
                    for c in self.compras: c.estornar()
                    self.compras.clear()
                    print("  ✔ Todas as compras excluídas e estoques revertidos.")

            elif op == "7": break
            else: print("  Opção inválida.")

    # ==================== MENU PRINCIPAL ====================
    def iniciar(self):
        while True:
            print("\n" + "="*62)
            print("        LOJA DE ROUPAS — SISTEMA DE GESTÃO POO")
            print("="*62)
            print("  1. Clientes")
            print("  2. Fornecedores")
            print("  3. Produtos")
            print("  4. Vendas")
            print("  5. Compras")
            print("  6. Sair")
            print("="*62)
            op = input("  Opção: ").strip()

            if op == "1": self.modulo_clientes()
            elif op == "2": self.modulo_fornecedores()
            elif op == "3": self.modulo_produtos()
            elif op == "4": self.modulo_vendas()
            elif op == "5": self.modulo_compras()
            elif op == "6":
                print("\n  Encerrando o sistema. Até logo!\n")
                break
            else:
                print("  Opção inválida.")


# =============================================================================
#  INICIALIZAÇÃO
# =============================================================================
if __name__ == "__main__":
    app = Loja()
    app.iniciar()