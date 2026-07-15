def calcular_frete(valor_compra):
    # REGRA DE NEGÓCIO: Frete grátis para compras de R$ 100,00 ou mais.
    if valor_compra >= 100: 
        return "Frete Grátis"
    else:
        return "Frete: R$ 20,00"

# ============ ÁREA DE TESTE ============
# Você pode executar este arquivo para ver o que ele imprime na tela.
print("Testando compra de R$ 150,00:", calcular_frete(150)) # Esperado: Frete Grátis
print("Testando compra de R$ 50,00 :", calcular_frete(50))  # Esperado: Frete R$ 20
print("Testando compra de R$ 100,00:", calcular_frete(100)) # Esperado: Frete Grátis

# O Erro (Ação Humana): O que o desenvolvedor pensou ou interpretou de forma incorreta ao ler a regra de negócio?
# foi a escolha do operador condicional
# O Defeito (Bug no Código): Em qual linha do arquivo frete.py o bug está escrito e o que está incorreto nela?
# linha 3
# A Falha (Comportamento Visível): Qual é o comportamento incorreto que o cliente final vê na tela?
# quando é 100 não recebia o desconto