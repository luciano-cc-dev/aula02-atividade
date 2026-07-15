def verificar_idade(idade):
    valor = ''
    if idade >= 18:
        valor += "Acesso Permitido"
    else:
        valor += "Acesso Negado"
        
    # Esta linha deveria salvar um log de segurança no terminal.
    # Por que ela nunca é executada pelo programa?
    print("LOG DE SEGURANÇA: Verificação de idade concluída com sucesso no sistema!")
    return valor

# --- ÁREA DE TESTE ---
# Você pode executar este arquivo para ver o que ele imprime na tela.
resultado = verificar_idade(20)
print("Resultado do sistema:", resultado)

# Onde está o "Código Morto" (a linha que nunca será executada pelo computador) neste arquivo?
#  era o print, pois quando algum return era excultado, ele saia da função
# Por que essa linha nunca é executada? Qual instrução de programação está impedindo o fluxo de chegar até ela?
# por conta dos returns