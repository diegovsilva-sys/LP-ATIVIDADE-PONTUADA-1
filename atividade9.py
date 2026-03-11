def avaliar_emprestimo():
    #solicitando dados
    try:
        renda_mensal = float(input("Digite o valor da sua renda mensal (R$): "))
        valor_emprestimo = float(input("Digite o valor total do empréstimo solicitado (R$): "))
        num_prestacoes = int(input("Digite o número de prestações desejadas: "))
    except ValueError:
        print("Por favor, insira apenas números válidos.")
        return

    # Cálculando financiamneto
    limite_emprestimo = renda_mensal * 10
    limite_prestacao = renda_mensal * 0.30
    valor_prestacao = valor_emprestimo / num_prestacoes

    # Verificação dos critérios
    criterio_valor = valor_emprestimo <= limite_emprestimo
    criterio_prestacao = valor_prestacao <= limite_prestacao

    # Resultado detalhado
    print("\n--- Análise do Empréstimo ---")
    print(f"Valor da prestação calculado: R$ {valor_prestacao:.2f}")
    print(f"Limite máximo da prestação (30% da renda): R$ {limite_prestacao:.2f}")
    print(f"Limite máximo do empréstimo (10x a renda): R$ {limite_emprestimo:.2f}")
    print("-----------------------------")

    if criterio_valor and criterio_prestacao:
        print("Resultado: Empréstimo CONCEDIDO!")
    else:
        print("Resultado: Empréstimo NEGADO.")
        
        # Explicando a recusa 
        if not criterio_valor:
            print("- Motivo: O valor total do empréstimo excede 10x a sua renda mensal.")
        if not criterio_prestacao:
            print("- Motivo: O valor da prestação excede 30% da sua renda mensal.")

# Executar
if __name__ == "__main__":
    avaliar_emprestimo()