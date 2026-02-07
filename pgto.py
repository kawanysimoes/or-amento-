valor_total = float(input("Digite o valor da compra: R$"))

opcao_pgto = '' 

while opcao_pgto != 'B' and opcao_pgto != 'DE' and opcao_pgto != 'C' and opcao_pgto != 'DI' and opcao_pgto != 'P':

      opcao_pgto = input('''selecione a forma de pagamento: '
(B) - Boleto 
(DE) - Debito                  
(C) - Credito
(DI) - Dinheiro 
(P) - Pix                   
 Escolha: ''').upper()
      
      if opcao_pgto != 'B' and opcao_pgto != 'DE' and opcao_pgto != 'C' and opcao_pgto != 'DI' and opcao_pgto != 'P':
          print('*****************************')
          print('Opção invalida! Você deve escolher uma das opções (B) / (DE) / (C) / (DI) / (P)')
          print('*************************')

          
mostra = True

valor_pagar = 0
# Boleto = 15% e Dinheiro = 10%
if opcao_pgto == 'B' or opcao_pgto == 'DI':
    valor_pagar= valor_total * 0.85

elif opcao_pgto == 'DE' or opcao_pgto == 'P':
    valor_pagar = valor_total * 0.90

else:

    mostra = False
    
    parcelar = input("deseja parcelar? (s)sim | (n)nao: ").lower()

    if parcelar == 'n':
      print(f'valor a pagar {valor_total}')

    else:
       
       n_parcela = int(input('digite a quantidade de parcelas:' ))

       valor_parcela = round(valor_total / n_parcela, 2)

       print(f'valor da parcela {valor_parcela} - numero de parcela {n_parcela} - valor total R$ {valor_total}')

if mostra:
   print(f'valor a pagar R$ {valor_pagar}')