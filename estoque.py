"""
Sistema de Controle de Estoque 
"""


# CONSTANTES (valores fixos que nao mudam durante a execucao)

CATEGORIAS = ("Vestuario", "Calcado", "Acessorio", "Equipamento")

# Valor MINIMO e MAXIMO permitido em estoque, por categoria (em unidades).
# Os indices seguem a mesma ordem da tupla CATEGORIAS.
MIN_ESTOQUE = (10, 5, 20, 3)
MAX_ESTOQUE = (100, 50, 200, 30)

MAX_TENTATIVAS_LOGIN = 3


# VARIAVEIS GLOBAIS (listas paralelas para armazenar os dados)


# Usuarios - cada usuario tem 3 entradas: codigo, nome, senha
codigos_usuarios = [1, 2, 3]
nomes_usuarios   = ["admin", "joao", "maria"]
senhas_usuarios  = ["admin123", "joao123", "maria123"]

# Produtos - cada produto tem 5 entradas: codigo, nome, categoria, quantidade, preco
codigos_produtos     = []
nomes_produtos       = []
categorias_produtos  = []
quantidades_produtos = []
precos_produtos      = []

usuario_logado = ""



# UTILITARIOS DE ENTRADA

def ler_inteiro(mensagem):
    """Le um numero inteiro do usuario, repetindo ate receber um valor valido."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("  >> Valor invalido. Digite um numero inteiro.")


def ler_float(mensagem):
    """Le um numero real (aceita virgula ou ponto)."""
    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("  >> Valor invalido. Digite um numero (ex: 49.90).")


def ler_categoria():
    """Exibe as categorias e retorna o indice da escolhida."""
    print("\n  Categorias disponiveis:")
    for i in range(len(CATEGORIAS)):
        print(f"    {i + 1} - {CATEGORIAS[i]} (min: {MIN_ESTOQUE[i]}, max: {MAX_ESTOQUE[i]})")
    while True:
        opcao = ler_inteiro("  Escolha a categoria (numero): ")
        if 1 <= opcao <= len(CATEGORIAS):
            return opcao - 1
        print("  >> Categoria invalida.")


def achar_indice_produto(codigo):
    """Retorna o indice do produto com o codigo informado, ou -1 se nao existir."""
    for i in range(len(codigos_produtos)):
        if codigos_produtos[i] == codigo:
            return i
    return -1


def achar_indice_usuario_por_nome(nome):
    for i in range(len(nomes_usuarios)):
        if nomes_usuarios[i] == nome:
            return i
    return -1



# LOGIN

def tela_login():
    """
    Solicita usuario e senha. Permite ate MAX_TENTATIVAS_LOGIN tentativas.
    Retorna o nome do usuario logado ou None se falhar.
    """
    global usuario_logado
    print("=" * 55)
    print("      SISTEMA DE CONTROLE DE ESTOQUE - LOGIN")
    print("=" * 55)

    tentativas = 0
    while tentativas < MAX_TENTATIVAS_LOGIN:
        nome = input("Usuario: ").strip()
        senha = input("Senha:   ").strip()

        indice = achar_indice_usuario_por_nome(nome)
        if indice != -1 and senhas_usuarios[indice] == senha:
            usuario_logado = nome
            print(f"\n  Bem-vindo(a), {nome}!\n")
            return nome

        tentativas += 1
        restantes = MAX_TENTATIVAS_LOGIN - tentativas
        if restantes > 0:
            print(f"  >> Usuario ou senha incorretos. Tentativas restantes: {restantes}\n")
        else:
            print("  >> Numero maximo de tentativas excedido. Encerrando.\n")

    return None



# CADASTRO DE USUARIO

def cadastrar_usuario():
    print("\n--- CADASTRO DE USUARIO ---")
    codigo = ler_inteiro("Codigo do usuario: ")
    # Verifica se o codigo ja existe
    for c in codigos_usuarios:
        if c == codigo:
            print("  >> Ja existe um usuario com esse codigo.")
            return

    nome = input("Nome do usuario: ").strip()
    if nome == "" or achar_indice_usuario_por_nome(nome) != -1:
        print("  >> Nome invalido ou ja cadastrado.")
        return

    senha = input("Senha: ").strip()
    if len(senha) < 3:
        print("  >> A senha deve ter pelo menos 3 caracteres.")
        return

    codigos_usuarios.append(codigo)
    nomes_usuarios.append(nome)
    senhas_usuarios.append(senha)
    print(f"  Usuario '{nome}' cadastrado com sucesso!")



# CADASTRO / EDICAO / DELECAO DE PRODUTO

def cadastrar_produto():
    print("\n--- CADASTRO DE PRODUTO ---")
    codigo = ler_inteiro("Codigo do produto: ")
    if achar_indice_produto(codigo) != -1:
        print("  >> Ja existe um produto com esse codigo.")
        return

    nome = input("Nome do produto: ").strip()
    if nome == "":
        print("  >> Nome invalido.")
        return

    indice_categoria = ler_categoria()
    categoria = CATEGORIAS[indice_categoria]

    quantidade = ler_inteiro("Quantidade em estoque: ")
    if quantidade < 0:
        print("  >> Quantidade nao pode ser negativa.")
        return

    # Validacao contra as constantes MIN_ESTOQUE / MAX_ESTOQUE
    if quantidade < MIN_ESTOQUE[indice_categoria]:
        print(f"  !! ATENCAO: quantidade abaixo do minimo ({MIN_ESTOQUE[indice_categoria]}) da categoria.")
    if quantidade > MAX_ESTOQUE[indice_categoria]:
        print(f"  >> Quantidade acima do maximo ({MAX_ESTOQUE[indice_categoria]}) permitido. Cadastro cancelado.")
        return

    preco = ler_float("Preco unitario (R$): ")
    if preco < 0:
        print("  >> Preco nao pode ser negativo.")
        return

    codigos_produtos.append(codigo)
    nomes_produtos.append(nome)
    categorias_produtos.append(categoria)
    quantidades_produtos.append(quantidade)
    precos_produtos.append(preco)
    print(f"  Produto '{nome}' cadastrado com sucesso!")


def editar_produto():
    print("\n--- EDICAO DE PRODUTO ---")
    if len(codigos_produtos) == 0:
        print("  >> Nenhum produto cadastrado.")
        return

    codigo = ler_inteiro("Codigo do produto a editar: ")
    i = achar_indice_produto(codigo)
    if i == -1:
        print("  >> Produto nao encontrado.")
        return

    print(f"  Produto atual: {nomes_produtos[i]} | {categorias_produtos[i]} "
          f"| qtd={quantidades_produtos[i]} | preco=R${precos_produtos[i]:.2f}")
    print("  Deixe em branco para manter o valor atual.\n")

    novo_nome = input(f"Novo nome ({nomes_produtos[i]}): ").strip()
    if novo_nome != "":
        nomes_produtos[i] = novo_nome

    trocar_cat = input("Alterar categoria? (s/n): ").strip().lower()
    if trocar_cat == "s":
        indice_categoria = ler_categoria()
        categorias_produtos[i] = CATEGORIAS[indice_categoria]

    nova_qtd = input(f"Nova quantidade ({quantidades_produtos[i]}): ").strip()
    if nova_qtd != "":
        try:
            q = int(nova_qtd)
            if q < 0:
                print("  >> Quantidade nao pode ser negativa.")
            else:
                # Verifica limites da categoria atual
                idx_cat = CATEGORIAS.index(categorias_produtos[i])
                if q > MAX_ESTOQUE[idx_cat]:
                    print(f"  >> Quantidade acima do maximo ({MAX_ESTOQUE[idx_cat]}). Nao alterada.")
                else:
                    quantidades_produtos[i] = q
                    if q < MIN_ESTOQUE[idx_cat]:
                        print(f"  !! ATENCAO: quantidade abaixo do minimo ({MIN_ESTOQUE[idx_cat]}).")
        except ValueError:
            print("  >> Valor invalido, quantidade nao alterada.")

    novo_preco = input(f"Novo preco ({precos_produtos[i]:.2f}): ").strip()
    if novo_preco != "":
        try:
            p = float(novo_preco.replace(",", "."))
            if p < 0:
                print("  >> Preco invalido.")
            else:
                precos_produtos[i] = p
        except ValueError:
            print("  >> Valor invalido, preco nao alterado.")

    print("  Produto atualizado com sucesso!")


def deletar_produto():
    print("\n--- DELECAO DE PRODUTO ---")
    if len(codigos_produtos) == 0:
        print("  >> Nenhum produto cadastrado.")
        return

    codigo = ler_inteiro("Codigo do produto a deletar: ")
    i = achar_indice_produto(codigo)
    if i == -1:
        print("  >> Produto nao encontrado.")
        return

    nome = nomes_produtos[i]
    confirma = input(f"Confirmar delecao de '{nome}'? (s/n): ").strip().lower()
    if confirma != "s":
        print("  Delecao cancelada.")
        return

    codigos_produtos.pop(i)
    nomes_produtos.pop(i)
    categorias_produtos.pop(i)
    quantidades_produtos.pop(i)
    precos_produtos.pop(i)
    print(f"  Produto '{nome}' removido com sucesso!")



# RELATORIO DE ESTOQUE

def listar_produtos():
    print("\n--- PRODUTOS EM ESTOQUE ---")
    if len(codigos_produtos) == 0:
        print("  (nenhum produto cadastrado)")
        return
    print(f"{'Codigo':<8}{'Nome':<22}{'Categoria':<14}{'Qtd':>6}{'Preco':>12}{'Subtotal':>14}")
    print("-" * 76)
    for i in range(len(codigos_produtos)):
        subtotal = quantidades_produtos[i] * precos_produtos[i]
        print(f"{codigos_produtos[i]:<8}{nomes_produtos[i][:20]:<22}"
              f"{categorias_produtos[i]:<14}{quantidades_produtos[i]:>6}"
              f"{precos_produtos[i]:>12.2f}{subtotal:>14.2f}")


def relatorio_estoque():
    print("\n" + "=" * 55)
    print(f"  RELATORIO DE ESTOQUE  -  Usuario logado: {usuario_logado}")
    print("=" * 55)

    listar_produtos()

    # ---- Calculos com operadores aritmeticos e lacos de repeticao ----
    total_unidades = 0
    valor_total = 0.0
    for i in range(len(codigos_produtos)):
        total_unidades = total_unidades + quantidades_produtos[i]
        valor_total = valor_total + quantidades_produtos[i] * precos_produtos[i]

    # Quantidade por categoria
    print("\n--- PORCENTAGEM DE ESTOQUE POR CATEGORIA ---")
    for j in range(len(CATEGORIAS)):
        qtd_categoria = 0
        for i in range(len(codigos_produtos)):
            if categorias_produtos[i] == CATEGORIAS[j]:
                qtd_categoria = qtd_categoria + quantidades_produtos[i]

        if total_unidades > 0:
            porcentagem = (qtd_categoria * 100) / total_unidades
        else:
            porcentagem = 0.0

        print(f"  {CATEGORIAS[j]:<12} -> {qtd_categoria:>4} un  ({porcentagem:6.2f}%) "
              f"| limites: [{MIN_ESTOQUE[j]} - {MAX_ESTOQUE[j]}]")

    print("-" * 55)
    print(f"  TOTAL de unidades em estoque : {total_unidades}")
    print(f"  VALOR total em estoque (R$)  : {valor_total:.2f}")
    print(f"  Usuario logado               : {usuario_logado}")
    print("=" * 55)



# MENU PRINCIPAL

def menu_principal():
    while True:
        print("\n" + "=" * 55)
        print(f"  MENU PRINCIPAL  -  Usuario: {usuario_logado}")
        print("=" * 55)
        print("  1 - Cadastro de Produto")
        print("  2 - Edicao de Produto")
        print("  3 - Delecao de Produto")
        print("  4 - Cadastrar Usuario")
        print("  5 - Ver Estoque / Relatorio")
        print("  0 - Sair")
        print("-" * 55)

        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            editar_produto()
        elif opcao == "3":
            deletar_produto()
        elif opcao == "4":
            cadastrar_usuario()
        elif opcao == "5":
            relatorio_estoque()
        elif opcao == "0":
            print(f"\n  Ate logo, {usuario_logado}!")
            break
        else:
            print("  >> Opcao invalida.")



# PONTO DE ENTRADA

def main():
    if tela_login() is not None:
        menu_principal()


if __name__ == "__main__":
    main()
