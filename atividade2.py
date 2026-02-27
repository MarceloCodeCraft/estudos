# Criando um cadastro simples

# Criando um dicionário vazio
cadastro = {}

# Pedindo os dados
cadastro["nome"] = input("Digite o nome: ")
cadastro["endereco"] = input("Digite o endereço: ")
cadastro["telefone"] = input("Digite o telefone: ")

# Imprimindo os dados
print("\n--- DADOS CADASTRADOS ---")
print("Nome:", cadastro["nome"])
print("Endereço:", cadastro["endereco"])
print("Telefone:", cadastro["telefone"])

