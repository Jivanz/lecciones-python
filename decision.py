vida = 100
daño = int(input('¿Cuanto daño recibes? '))
vida = vida - daño

if vida < 20:
	print('¡Usa pocion ya!')
else:
	print("sigues peleando. Vida:", vida)

vida = 100
daño = int(input('¿Cuanto daño recibes? '))
vida = vida - daño
if vida < 30:
	print('¡Cuidado!')
if vida < 20:
	print('¡Usa pocion ya!')
else:
	print('Todo bien')