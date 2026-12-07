nome = input('Digite seu nome: ')
idade = int(input('Digite sua idade: '))
altura = float(input('Digite sua altura: '))

ehMaior =  idade >= 18
ehAlto = altura >= 1.70

pode_entrar = ehMaior && ehAlto

if pode_entrar:
	print('Pode entrar')
else:
	print('Não pode entrar')

