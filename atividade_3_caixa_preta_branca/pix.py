def transferir_pix(saldo_conta, valor_transferencia):
    # Caminho lógico 1: Validação de valor nulo ou negativo
    if valor_transferencia <= 0:
        return "Erro: Valor inválido"
    
    # Caminho lógico 2: Validação de saldo
    if valor_transferencia > saldo_conta:
        return "Erro: Saldo insuficiente"
        
    # Caminho lógico 3: Sucesso
    saldo_conta = saldo_conta - valor_transferencia
    return "Sucesso: Transferência realizada"

# --- ÁREA DE TESTE (CAIXA BRANCA) ---
# O seu objetivo é garantir que o sistema passa por todos os 'return' acima.
# Escreva abaixo os seus testes (um exemplo já está feito):

# Exemplo: Forçando o Caminho 1 (Valor inválido)
print("Teste Caminho 1:", transferir_pix(saldo_conta=500, valor_transferencia=100))

# Escreva os seus próximos testes aqui:
print("Teste Caminho 2:", transferir_pix(saldo_conta=50, valor_transferencia=200))
print("Teste Caminho 3:", transferir_pix(saldo_conta=100, valor_transferencia=0))


# Analise os blocos if. Quantos "caminhos lógicos" diferentes o sistema pode tomar? (Ou seja, de quantas formas diferentes a função pode terminar com um return?).
# pode tomar 3
# No final do ficheiro pix.py, escreva linhas de código (print) para testar todos os caminhos lógicos possíveis, garantindo que o seu teste passa por todas as partes do código.
# feito!