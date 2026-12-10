for oleada in range(1,6):
	print('Oleada', oleada)
vida = 100
while vida > 0:
	vida = vida - 25
	print('Vida', vida)
print('Game over')

for oleada in range(1,11):
	print('Oleada', oleada)
	if oleada == 5:
		print('El Subjefe aparecio')
	if oleada == 10:
		print('!Jefe Final¡')