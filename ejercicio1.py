# Parte 1: de arriba hacia abajo (derecha a izquierda)
for i in range(10):
    spaces = ' ' * (9 - i)
    print(spaces + '*')

# Parte 2: de abajo hacia arriba (izquierda a derecha)
for i in range(10):
    spaces = ' ' * i
    print(spaces + '*')