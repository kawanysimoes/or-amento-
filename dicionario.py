Veiculos = {
    'DMF-2230':['Gol', 'VW', 'preto'],
    'FKL-7402':['Fiesta', 'Ford', 'prata'],
    'GHZ-8229':['fox', 'GM', 'Vermelho']
}

# a linha abaixo busca um veiculo especifico 
#print(Veiculos.get('GHZ-8229'))

Veiculos['DMF-2230'] = ['sandero', 'renalt', 'prata']

#print("veiculos cadastrado")
#print(Veiculos)

# retornando apenas chaves do dicionario
print(Veiculos.keys())

# a linha abaixo retorna apenas valores do dicionario 
print(Veiculos.value())

placa = input('digite a placa do veiculo: ')
modelo = input('digite o modelo do veiculo: ')
marca = input('digite a marca do veiculo: ')
cor = input('digite a cor do veiculo: ')

Veiculos[placa]= [modelo,marca,cor]

for chaves, dados in Veiculos.items():
    print(f'placa..........{chaves}')
    print(f'modelo.........{dados[0]}')
    print(f'marca..........{dados[1]}')
    print(f'cor............{dados[2]}')
    print()