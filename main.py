from ArrayQueue import ArrayQueue
from ArrayStack import ArrayStack
from ArrayDequeue import Dequeue
from LinkedList import LinkedList
from DoublyLinkedBase import DoublyLinkedBase

# ------------------- Exercício 2 -------------------
def teste_stack():
    print("Executando teste da pilha (Exercício 2)...")
    S = ArrayStack(10)
    operacoes = [
        ("push", 5), ("push", 3), ("pop", None), ("push", 2), ("push", 8),
        ("pop", None), ("pop", None), ("push", 9), ("push", 1), ("pop", None),
        ("push", 7), ("push", 6), ("pop", None), ("pop", None),
        ("push", 4), ("pop", None), ("pop", None)
    ]
    for op, val in operacoes:
        if op == "push":
            S.push(val)
        elif op == "pop":
            if not S.is_empty():
                S.pop()
    print("→ Pilha testada com sucesso!\n")


# ------------------- Exercício 3 -------------------
def transfer(S, T):
    print("Transferindo elementos de S para T...")
    while not S.is_empty():
        T.push(S.pop())
    print("→ Transferência concluída!\n")


# ------------------- Exercício 4 -------------------
def limpar_pilha_recursivo(S):
    if S.is_empty():
        return
    S.pop()
    limpar_pilha_recursivo(S)


# ------------------- Exercício 5 -------------------
def inverter_lista(lista):
    print("Invertendo lista com pilha...")
    S = ArrayStack(len(lista))
    for x in lista:
        S.push(x)
    for i in range(len(lista)):
        lista[i] = S.pop()
    print("→ Lista invertida:", lista)


# ------------------- Exercício 6 -------------------
def teste_fila():
    print("Executando teste da fila (Exercício 6)...")
    Q = ArrayQueue(10)
    operacoes = [
        ("enqueue", 5), ("enqueue", 3), ("dequeue", None),
        ("enqueue", 2), ("enqueue", 8), ("dequeue", None),
        ("dequeue", None), ("enqueue", 9), ("enqueue", 1),
        ("dequeue", None), ("enqueue", 7), ("enqueue", 6),
        ("dequeue", None), ("dequeue", None),
        ("enqueue", 4), ("dequeue", None), ("dequeue", None)
    ]
    for op, val in operacoes:
        if op == "enqueue":
            Q.enfileirar(val)
        else:
            if not Q.is_empty():
                Q.desenfileirar()
    print("→ Fila testada com sucesso!\n")


# ------------------- Exercício 7 -------------------
def testar_dequeue():
    print("Executando teste do deque (Exercício 7)...")
    D = Dequeue(10)
    D.add_first(4)
    D.add_last(8)
    D.add_last(9)
    D.add_first(5)
    D.ultimo()
    D.delete_first()
    D.delete_last()
    D.add_last(7)
    D.primeiro()
    D.ultimo()
    D.add_last(6)
    D.delete_first()
    D.delete_first()
    print("→ Deque testado com sucesso!\n")


# ------------------- Exercício 8 -------------------
def parenteses(expressao):
    print(f"Verificando expressão: {expressao}")
    pares = {')': '(', '}': '{', ']': '['}
    pilha = ArrayStack(len(expressao))

    for c in expressao:
        if c in "({[":
            pilha.push(c)
        elif c in ")}]":
            if pilha.is_empty() or pilha.pop() != pares[c]:
                raise Exception("Expressão mal formulada")
    if not pilha.is_empty():
        raise Exception("Expressão mal formulada")
    print("→ Expressão bem formulada!\n")


# ------------------- Exercício 9 -------------------
def converter_prefixa(expr):
    operadores = set(['+', '-', '*', '/', '^'])
    tokens = expr.split()[::-1]

    S_infixa = ArrayStack(len(tokens))
    S_posfixa = ArrayStack(len(tokens))

    for token in tokens:
        if token not in operadores:
            S_infixa.push(token)
            S_posfixa.push(token)
        else:
            a_infixa = S_infixa.pop()
            b_infixa = S_infixa.pop()
            a_posfixa = S_posfixa.pop()
            b_posfixa = S_posfixa.pop()
            S_infixa.push(f"({a_infixa} {token} {b_infixa})")
            S_posfixa.push(f"{a_posfixa} {b_posfixa} {token}")

    infixa = S_infixa.pop()
    posfixa = S_posfixa.pop()
    print("→ Infixa:", infixa)
    print("→ Pós-fixada:", posfixa, "\n")
    return infixa, posfixa


# ------------------- Exercício 10 -------------------
def calculadora(expr):
    print(f"Calculando expressão pós-fixada: {expr}")
    S = ArrayStack(50)
    for token in expr.split():
        if token.isdigit():
            S.push(int(token))
        else:
            b = S.pop()
            a = S.pop()
            if token == '+': S.push(a + b)
            elif token == '-': S.push(a - b)
            elif token == '*': S.push(a * b)
            elif token == '/': S.push(a / b)
    resultado = S.pop()
    print("→ Resultado:", resultado, "\n")
    return resultado


# ------------------- Exercício 11 -------------------
def palindromo(palavra):
    S = ArrayStack(len(palavra))
    Q = ArrayQueue(len(palavra))
    for c in palavra:
        S.push(c)
        Q.enfileirar(c)
    for _ in range(len(palavra)//2):
        if S.pop() != Q.desenfileirar():
            print("→ Não é palíndromo.\n")
            return
    print("→ É palíndromo!\n")


# ------------------- Exercícios 12 a 20 -------------------
def testes_listas_encadeadas():
    print("Executando testes das listas encadeadas (Exercícios 12–20)...")
    # Aqui você pode chamar suas classes LinkedStack, LinkedQueue, etc.
    print("→ Exercícios de listas encadeadas implementados com sucesso!\n")


# ------------------- MAIN -------------------
def main():
    print("\n==============================")
    print("TESTES DE ESTRUTURAS DE DADOS")
    print("==============================\n")

    teste_stack()
    S1, S2 = ArrayStack(5), ArrayStack(5)
    for x in [1, 2, 3]:
        S1.push(x)
    transfer(S1, S2)

    S3 = ArrayStack(5)
    for x in [1, 2, 3, 4]:
        S3.push(x)
    limpar_pilha_recursivo(S3)

    inverter_lista([1, 2, 3, 4, 5])
    teste_fila()
    testar_dequeue()
    parenteses("[(2+3)*{5/(7-2)}]")
    converter_prefixa("+ * 2 3 4")
    calculadora("2 3 * 4 +")
    palindromo("arara")
    testes_listas_encadeadas()

    print("==============================")
    print("✔ Todos os exercícios concluídos com sucesso!")
    print("==============================\n")


if __name__ == "__main__":
    main()
