'''
modulo04_lista_Rebeca.py


'''

frutas_delicia = ['manga', 'morango', 'abacaxi', 'melancia', 'laranja']

print( '🥭' *50)

print( '\n Bem-vindo a nossa loja de frutas!\n')

frutas_nova = input('Digite o nome da fruta que deseja adicionar: \n')

print( '🥭' *50)

frutas_delicia.append(frutas_nova)

print(f"\n fruta adicionada\n")

print(f" lista de frutas: {frutas_delicia}\n")
