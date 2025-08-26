contato = {}

print('\n---------------CADASTRO DE CONTATO------------------')
nome = input("Digite o nome do contato: ")
telefone = input("Digite o número de telefone: ")
email = input("Digite o endereço de e-mail: ")

contato["Nome"] = nome
contato["Telefone"] = telefone
contato["Email"] = email

print("\n--- Informações do contato ---")
for chave, valor in contato.items():
    print(f"{chave}: {valor}")

print('\n')
