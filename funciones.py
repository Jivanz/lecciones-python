def saludar(nombre):
	print('Hola,', nombre)

saludar('Jivanz')
saludar('Sofia')

def contar_objetos(inventario):
	return len(inventario)


inventario = ['espada', 'pocion', 'escudo']
print(contar_objetos(inventario))

	
inventario = ['espada', 'pocion', 'escudo']
print(contar_objetos(inventario))

def mostrar_inventario(inventario):
	for objeto in inventario:
		print('-', objeto)

inventario = ['Pocion', 'Llave', 'Espada']

def agregar_objeto(inventario, objeto):
	inventario.append(objeto)
	mostrar_inventario(inventario)

agregar_objeto(inventario, 'brujula')
agregar_objeto(inventario, 'mapa')

mostrar_inventario