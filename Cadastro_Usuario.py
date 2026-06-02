
from datetime import datetime
import pandas as pd

lista_clientes_cadastrados = []

id_cliente = 1
while True:

    print('\n====================> Cadastro de Novo Cliente <====================')

#Validação nome
    
    while True:
        nome =  input('Nome: ')
        if len(nome) > 10:
            break
        else:
            print(f'[ERRO]Nome inválido! O nome deve ter no minimo 10 caracteres, você digitou {len(nome)}')
    
#Validação CPF

    while True:
        
        cpf = input('CPF (Digite apenas números) ')
        if cpf.isdigit() and len(cpf) == 11:
            break

        else:
            print('[ERRO] CPF Inválido! Digite apenas os 11 números, sem pontos ou traços')
            print('-'*40)
#Validação da data  

    while True:
        data_input = input('Data Nascimento: (DD/MM/AAAA) ')
        try:
            data_valida = datetime.strptime(data_input, '%d/%m/%Y')
            data_nascimento = data_valida.strftime('%d/%m/%Y')
       
   
#Pegando sua idade para saber se é maior que 18 e menor que 75    
    
            ano_atual = datetime.now().year
            hoje = datetime.now()
            idade = ano_atual - data_valida.year

            if (hoje.month, hoje.day) < (data_valida.month, data_valida.day):
                idade -= 1

            if 18 <= idade <= 75:
                break
            else:
                print(f'[ERRO] Idade de {idade} anos não permitida! O sistema aceita apenas entre 18 e 74 anos.')
                print('-'*60)
        
        except ValueError:
            print('[ERRO] Formato inválido ou data inexistente!')
            print('-'*40)
    

    email = input('Email: ')

    cliente_cadastrado = {

        'Id': id_cliente,
        'Nome': nome,
        'Cpf' : cpf,
        'Data Nascimento' : data_nascimento,
        'Idade' : idade,
        'Email' : email,


                        }

    lista_clientes_cadastrados.append(cliente_cadastrado)
    id_cliente += 1

    while True:
        opcao = input('Deseja cadastrar novo usuario? \n[1]Sim\n[2]Não\n')
        if opcao == '1':
            break
            
        elif opcao == '2':
            print('Finalizando cadastro')
            break
            
            
        else:
            print('Opção invalida, escolha apenas opção 1 ou 2')
            
    if opcao == '2':
        break

print('\n' + '='*20 + ' CLIENTES CADASTRADOS ' + '='*20)

for cliente in lista_clientes_cadastrados:
    print(f"ID: {cliente['Id']}")
    print(f"Nome: {cliente['Nome']}")
    print(f"CPF: {cliente['Cpf']}")
    print(f"Data de Nascimento: {cliente['Data Nascimento']}")
    print(f"Idade: {idade}")
    print(f"E-mail: {cliente['Email']}")
    print('-' * 60)


#Exibi o DataFrame para confirmação

tabela_clientes =  pd.DataFrame(lista_clientes_cadastrados)
print(tabela_clientes)

relatorio = input('Deseja gerar um excel desse relatório? \n[1]Sim\n[2]Não\n')

if relatorio == '1':
    
    tabela_clientes.to_excel('cadastro_clientes.xlsx', index=False)
    print('Arquivo Excel Gerado com sucesso!')
else:
    print('Finalizando Cadastro...')


