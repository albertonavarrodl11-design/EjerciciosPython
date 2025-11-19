def patron_numerico_v1(n):
    num = n - 1  # como en el ejemplo: altura 5 → usa 4
    for i in range(1, n + 1):
        linea = ""
        for j in range(1, n + 1):
            if j == n - i + 1 or j == n:
                linea += str(num) + " "
            else:
                linea += "  "
        print(linea)

# Ejemplo con altura 5
patron_numerico_v1(5)