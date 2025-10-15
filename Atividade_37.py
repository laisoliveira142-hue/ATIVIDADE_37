# Validação de CPF Simples
# Peça ao usuário para digitar um CPF (apenas números). Se ele tiver exatamente 11 dígitos, exiba “CPF válido.” Caso contrário, exiba “CPF inválido.”
cpf= (input("Insira seu CPF:"))
if len(cpf) == 11:
    print("CPF valido!")
else: print("CPF invalido")