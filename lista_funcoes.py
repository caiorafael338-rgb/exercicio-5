# ===============================
# LISTA DE EXERCÍCIOS - FUNÇÕES
# ===============================

# 1. Quantidade de dígitos
def qtd_digitos(n):
    return len(str(abs(n)))


# 2. Reverso do número
def reverso(n):
    sinal = -1 if n < 0 else 1
    return sinal * int(str(abs(n))[::-1])


# 3. Data por extenso
def data_extenso(data):
    meses = [
        "janeiro", "fevereiro", "março", "abril", "maio", "junho",
        "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"
    ]
    try:
        d, m, a = map(int, data.split("/"))
        if m < 1 or m > 12 or d < 1 or d > 31:
            return None
        return f"{d} de {meses[m-1]} de {a}"
    except:
        return None


# 4. Moldura
def moldura(linhas=1, colunas=1):
    linhas = max(1, min(20, linhas))
    colunas = max(1, min(20, colunas))

    for i in range(linhas):
        if i == 0 or i == linhas - 1:
            print("+" + "-" * (colunas - 2) + "+" if colunas > 1 else "+")
        else:
            print("|" + " " * (colunas - 2) + "|" if colunas > 1 else "|")


# 5. Temperatura
def celsius_para_fahrenheit(c):
    return (c * 9/5) + 32


def fahrenheit_para_celsius(f):
    return (f - 32) * 5/9


def menu_temperatura():
    while True:
        print("\n1 - Celsius para Fahrenheit")
        print("2 - Fahrenheit para Celsius")
        print("0 - Sair")
        op = input("Escolha: ")

        if op == "1":
            c = float(input("Celsius: "))
            print("Resultado:", celsius_para_fahrenheit(c))
        elif op == "2":
            f = float(input("Fahrenheit: "))
            print("Resultado:", fahrenheit_para_celsius(f))
        elif op == "0":
            break


# 6. Fibonacci (recursivo)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


def mostrar_fibonacci(n):
    for i in range(n):
        print(fibonacci(i), end=" ")
    print()


# 7. Número perfeito
def eh_perfeito(n):
    soma = sum(i for i in range(1, n) if n % i == 0)
    return soma == n


def listar_perfeitos(n):
    for i in range(1, n+1):
        if eh_perfeito(i):
            print(i)


# 8. Conversão de hora
def converte_hora(h, m):
    periodo = 'A' if h < 12 else 'P'
    h = h % 12
    if h == 0:
        h = 12
    return h, m, periodo


def exibe_hora(h, m, p):
    print(f"{h}:{m:02d} {'A.M.' if p == 'A' else 'P.M.'}")


def loop_horas():
    while True:
        h = int(input("Hora (0-23): "))
        m = int(input("Minuto: "))
        h2, m2, p = converte_hora(h, m)
        exibe_hora(h2, m2, p)

        cont = input("Deseja continuar? (s/n): ")
        if cont.lower() != 's':
            break


# 9. Pagamentos
def valor_pagamento(valor, dias):
    if dias == 0:
        return valor
    return valor * 1.03 + dias * (valor * 0.001)


def sistema_pagamentos():
    total = 0
    qtd = 0

    while True:
        valor = float(input("Valor da prestação (0 para sair): "))
        if valor == 0:
            break

        dias = int(input("Dias de atraso: "))
        pagamento = valor_pagamento(valor, dias)

        print("Valor a pagar:", pagamento)
        total += pagamento
        qtd += 1

    print("\nRelatório do dia:")
    print("Quantidade:", qtd)
    print("Total pago:", total)


# 10. Sistema de pedidos (CRUD)
pedidos = []


def cadastrar_pedido():
    nome = input("Nome do cliente: ")
    item = input("Item: ")
    qtd = int(input("Quantidade: "))
    preco = float(input("Preço unitário: "))

    pedidos.append({
        "nome": nome,
        "item": item,
        "qtd": qtd,
        "preco": preco
    })


def listar_pedidos():
    print("\nPedidos cadastrados:")
    for i, p in enumerate(pedidos):
        total = p["qtd"] * p["preco"]
        print(
            f"{i} - {p['nome']} | {p['item']} | {p['qtd']} | {p['preco']} | Total: {total}")


def atualizar_pedido():
    i = int(input("Índice do pedido: "))
    if 0 <= i < len(pedidos):
        pedidos[i]["item"] = input("Novo item: ")
        pedidos[i]["qtd"] = int(input("Nova quantidade: "))


def remover_pedido():
    i = int(input("Índice do pedido: "))
    if 0 <= i < len(pedidos):
        pedidos.pop(i)


def menu_pedidos():
    while True:
        print("\n1 - Cadastrar pedido")
        print("2 - Listar pedidos")
        print("3 - Atualizar pedido")
        print("4 - Remover pedido")
        print("5 - Sair")

        op = input("Escolha: ")

        if op == "1":
            cadastrar_pedido()
        elif op == "2":
            listar_pedidos()
        elif op == "3":
            atualizar_pedido()
        elif op == "4":
            remover_pedido()
        elif op == "5":
            break


# ===============================
# FUNÇÃO PRINCIPAL (MAIN)
# ===============================
def menu_principal():
    while True:
        print("\n===== MENU DE EXERCÍCIOS =====")
        print("1 - Quantidade de dígitos")
        print("2 - Reverso do número")
        print("3 - Data por extenso")
        print("4 - Desenhar moldura")
        print("5 - Conversor de temperatura")
        print("6 - Fibonacci")
        print("7 - Números perfeitos")
        print("8 - Conversão de hora")
        print("9 - Sistema de pagamentos")
        print("10 - Sistema de pedidos")
        print("0 - Sair")

        op = input("Escolha uma opção: ")

        if op == "1":
            n = int(input("Digite um número: "))
            print("Quantidade de dígitos:", qtd_digitos(n))

        elif op == "2":
            n = int(input("Digite um número: "))
            print("Reverso:", reverso(n))

        elif op == "3":
            data = input("Digite a data (DD/MM/AAAA): ")
            resultado = data_extenso(data)
            print("Resultado:", resultado if resultado else "Data inválida")

        elif op == "4":
            l = int(input("Linhas: "))
            c = int(input("Colunas: "))
            moldura(l, c)

        elif op == "5":
            menu_temperatura()

        elif op == "6":
            n = int(input("Quantidade de termos: "))
            mostrar_fibonacci(n)

        elif op == "7":
            n = int(input("Mostrar perfeitos até: "))
            listar_perfeitos(n)

        elif op == "8":
            loop_horas()

        elif op == "9":
            sistema_pagamentos()

        elif op == "10":
            menu_pedidos()

        elif op == "0":
            print("Encerrando programa...")
            break

        else:
            print("Opção inválida!")


def main():
    menu_principal()


if __name__ == "__main__":
    main()
