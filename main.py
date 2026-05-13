#!/usr/bin/env python3
history = []

def calc(a, op, b):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b if b else None

def main():
    print("=== Calculadora Python ===")
    while True:
        print("\n[1] Calcular  [2] Histórico  [3] Sair")
        c = input("> ").strip()
        if c == "1":
            try:
                a = float(input("Primeiro: "))
                op = input("Op (+,-,*,/): ")
                b = float(input("Segundo: "))
                r = calc(a, op, b)
                if r is None: print("Erro: divisão por zero")
                else:
                    expr = f"{a} {op} {b} = {r}"
                    history.append(expr)
                    print(f"= {r}")
            except ValueError: print("Entrada inválida")
        elif c == "2":
            print("\n".join(f"{i+1}. {h}" for i,h in enumerate(history)) or "Vazio")
        elif c == "3": break

if __name__ == "__main__":
    main()
