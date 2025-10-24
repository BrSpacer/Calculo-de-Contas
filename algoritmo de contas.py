print('Tabela de Contas:')

def mostrar(contas):
    print()
    for nome, valor in contas.items():
        print(f"{nome} = {valor:.2f}")
    print(f"Total = {sum(contas.values()):.2f}\n")

def adicionar(contas, nome, valor):
    # adiciona novo nome ou acumula se já existir
    contas[nome] = contas.get(nome, 0) + valor

def main():
    contas = {"senac": 99, "empréstimo": 350, "Moto": 425, 'Acadêmia': 115}
    mostrar(contas)

    # exemplo interativo (pressione Enter no nome para sair)
    while True:
        nome = input("Nome da conta (ou Enter para sair): ").strip()
        if not nome:
            break
        try:
            valor = float(input("Valor: ").strip())
        except ValueError:
            print("Valor inválido. Tente de novo.")
            continue
        adicionar(contas, nome, valor)
        mostrar(contas)

if __name__ == "__main__":
    main()