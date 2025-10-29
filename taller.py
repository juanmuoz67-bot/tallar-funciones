barra_separadora = "=" * 100

print(f"\n{barra_separadora}")

print("\nEJERCICIO # 1\n")

def sumatoria_1d(arr):
    sumador_elementos = 0
    for i in arr:
        sumador_elementos = sumador_elementos + i
        
    return sumador_elementos

# Pruebas: Arreglo vacio []

arr_vacio = []
resultado = sumatoria_1d(arr_vacio)
print(f"Prueba arreglo vacio [] => valor esperado de la sumatoria: '0' => resultado = {resultado} => {'OK' if resultado == 0 else 'FALLA'}")
        
# Pruebas: Arreglo 5 [5]

arr_cinco = [5]
resultado = sumatoria_1d(arr_cinco)
print(f"Prueba arreglo 5 [5] => valor esperado de la sumatoria: '5' => resultado = {resultado} => {'OK' if resultado == 5 else 'FALLA'}")

# Pruebas: Arreglo enteros positivos [1, 2, 3]

arr_positivo = [1, 2, 3]
resultado = sumatoria_1d(arr_positivo)
print(f"Prueba arreglo enteros positivos [1, 2, 3] => valor esperado de la sumatoria: '6' => resultado = {resultado} => {'OK' if resultado == 6 else 'FALLA'}")

# Pruebas: Arreglo mixto, enteros positivos y enteros negativos

arr_mixto = [-2, 3, -1]
resultado = sumatoria_1d(arr_mixto)
print(f"Prueba arreglo mixto [-2, 3, -1] => valor esperado de la sumatoria: '0' => resultado = {resultado} => {'OK' if resultado == 0 else 'FALLA'}")

print(f"\n{barra_separadora}")

print("\nEJERCICIO # 2\n")

def cuenta_elementos(arr, umbral):
    contador = 0
    
    for i in arr:
        if i >= umbral:
            contador = contador + 1
    return contador

# Pruebas: Arreglo [12, 8, 15, 19, 10, 14], umbral: 14

arr_catorce = [12, 8, 15, 19, 10, 14]
umbral_catorce = 14
resultado_catorce = cuenta_elementos(arr_catorce, umbral_catorce)
print(f"Pueba arreglo {arr_catorce} => Umbral: {umbral_catorce} => Cantidad de elementos > ó = al umbral: {resultado_catorce}")

# Pruebas: Arreglo [1, 1, 1], umbral: 2

arr_tripleuno = [1, 1, 1]
umbral_dos = 2
resultado_dos = cuenta_elementos(arr_tripleuno, umbral_dos)
print(f"Pueba arreglo {arr_tripleuno} => Umbral: {umbral_dos} => Cantidad de elementos > ó = al umbral: {resultado_dos}")

print(f"\n{barra_separadora}")

print("\nEJERCICIO # 3\n")

def es_ordenado_asc(arr) -> bool:
    
    n = len(arr)
    
    if n <= 1:
        return True
    
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            return False
        
    return True

# Pruebas: arreglo []

resultado_vacio = es_ordenado_asc(arr_vacio)
print(f"Prueba arreglo vacio [] => Resultado esperado: True => Resultado: {resultado_vacio}")

# Pruebas: arreglo [3]

arr_tres = [3]
resultado_tres = es_ordenado_asc(arr_tres)
print(f"Prueba arreglo tres [3] => Resultado esperado: True => Resultado: {resultado_tres}")

# Pruebas: [1, 2, 2, 5]

arr_dos_repetido = [1, 2, 2, 5]
resultado_dos_repetido = es_ordenado_asc(arr_dos_repetido)
print(f"Prueba arreglo dos números repetidos [1, 2, 2, 5] => Resultado esperado: True => Resultado: {resultado_dos_repetido}")

# Pruebas: [3, 2, 4]

arr_desordenado = [3, 2, 4]
resultado_desordenado = es_ordenado_asc(arr_desordenado)
print(f"Prueba arreglo desordenado [3, 2, 4] => Resultado esperado: False => Resultado: {resultado_desordenado}")

print(f"\n{barra_separadora}")

print("\nEJERCICIO # 4\n")

def insertar_en_pos(arr, pos, x):
    if pos < 0 or pos > len(arr):
        raise ValueError("Posición fuera de rango")
    
    nueva_lista = [None] * (len(arr) + 1)
    for i in range(pos):
        nueva_lista[i] = arr[i]
    nueva_lista[pos] = x
    for i in range(pos, len(arr)):
        nueva_lista[i + 1] = arr[i]
    return nueva_lista

def probar_insertar_en_pos():
    print(insertar_en_pos([10, 20, 30, 40], 2, 25))  
    print(insertar_en_pos([], 0, 5))                 
    print(insertar_en_pos([1, 2, 3], 3, 4))        
    
    try:
        insertar_en_pos([1, 2, 3], 5, 9) 
    except ValueError as e:
        print("Error esperado:", e)


probar_insertar_en_pos()



print(f"\n{barra_separadora}")

print("\nEJERCICIO # 5\n")

def eliminar_en_pos(arr, pos):
    if pos < 0 or pos >= len(arr):
        raise ValueError("Posición fuera de rango")
    
    nueva = [None] * (len(arr) - 1)
    
    for i in range(pos):
        nueva[i] = arr[i]
    
    for i in range(pos + 1, len(arr)):
        nueva[i - 1] = arr[i]
    
    return nueva

def probar_eliminar_en_pos():
    print(eliminar_en_pos([4, 6, 8, 10, 12], 2))
    print(eliminar_en_pos([1], 0)) 
    print(eliminar_en_pos([5, 7, 9], 1)) 
    
    try:
        eliminar_en_pos([10, 20, 30], 5)
    except ValueError as e:
        print("Error esperado:", e)

probar_eliminar_en_pos()

print(f"\n{barra_separadora}")

print("\nEJERCICIO # 6\n")

def burbuja(arr):
    n = len(arr)
    nueva = [arr[i] for i in range(n)]
    for i in range(n):
        for j in range(0, n - i - 1):
            if nueva[j] > nueva[j + 1]:
                temp = nueva[j]
                nueva[j] = nueva[j + 1]
                nueva[j + 1] = temp
    return nueva

print(burbuja([4, 2, 5, 1, 3]))  
print(burbuja([1, 2, 3, 2, 1]))  

print(f"\n{barra_separadora}")

print("\nEJERCICIO # 7\n")

def insertar_en_pos(arr, pos, x):
    if pos < 0 or pos > len(arr):
        raise ValueError("Posición fuera de rango")
    nueva = [None] * (len(arr) + 1)
    for i in range(pos):
        nueva[i] = arr[i]
    nueva[pos] = x
    for i in range(pos, len(arr)):
        nueva[i + 1] = arr[i]
    return nueva

def eliminar_en_pos(arr, pos):
    if pos < 0 or pos >= len(arr):
        raise ValueError("Posición fuera de rango")
    nueva = [None] * (len(arr) - 1)
    for i in range(pos):
        nueva[i] = arr[i]
    for i in range(pos + 1, len(arr)):
        nueva[i - 1] = arr[i]
    return nueva

def burbuja(arr):
    n = len(arr)
    nueva = [arr[i] for i in range(n)]
    for i in range(n):
        for j in range(0, n - i - 1):
            if nueva[j] > nueva[j + 1]:
                temp = nueva[j]
                nueva[j] = nueva[j + 1]
                nueva[j + 1] = temp
    return nueva

def insercion(arr):
    n = len(arr)
    nueva = [arr[i] for i in range(n)]
    for i in range(1, n):
        key = nueva[i]
        j = i - 1
        while j >= 0 and nueva[j] > key:
            nueva[j + 1] = nueva[j]
            j -= 1
        nueva[j + 1] = key
    return nueva

print("---- Insertar en posición ----")
print(insertar_en_pos([10, 20, 30, 40], 2, 25))  

print("\n---- Eliminar en posición ----")
print(eliminar_en_pos([4, 6, 8, 10, 12], 2))  

print("\n---- Burbuja ----")
print(burbuja([4, 2, 5, 1, 3]))

print("\n---- Inserción ----")
print(insercion([4, 2, 5, 1, 3]))  

print("\n---- Comparación Burbuja vs Inserción ----")
lista = [5, 3, 4, 1, 2]
print("Original:", lista)
print("Burbuja:", burbuja(lista))
print("Inserción:", insercion(lista))

print(f"\n{barra_separadora}")

print("\nEJERCICIO # 8\n")

def buscar_lineal(arr, objetivo):
 
    for i in range(len(arr)):
        if arr[i] == objetivo:
            return i  
    return -1  

print(buscar_lineal([7, 2, 9, 4, 2], 2))  
print(buscar_lineal([7, 2, 9, 4, 2], 5))  
print(buscar_lineal([], 1))               
print(buscar_lineal([3, 3, 3], 3))      

print(f"\n{barra_separadora}")

print("\nEJERCICIO # 9\n") 

def buscar_binaria_slicing(arr, objetivo, inicio=0):
    
    n = len(arr)
    if n == 0:
        return -1  

    medio = n // 2

    if arr[medio] == objetivo:
        return inicio + medio
    elif arr[medio] < objetivo:
       
        return buscar_binaria_slicing(arr[medio + 1:], objetivo, inicio + medio + 1)
    else:
    
        return buscar_binaria_slicing(arr[:medio], objetivo, inicio)


print(buscar_binaria_slicing([1, 2, 4, 5, 9], 5))      
print(buscar_binaria_slicing([1, 2, 4, 5, 9], 6))      
print(buscar_binaria_slicing([1, 2, 4, 5, 5, 9], 5))   
print(buscar_binaria_slicing([], 1))        

print(f"\n{barra_separadora}")

print("\nEJERCICIO # 10\n")

def suma_total_2d_rec(m):
   
    if m == []:
        return 0  
    else:
       
        return suma_fila(m[0]) + suma_total_2d_rec(m[1:])

def suma_fila(fila):

    if fila == []:
        return 0  
    else:
        return fila[0] + suma_fila(fila[1:])


matriz_2x3 = [
    [1, 2, 3],
    [4, 5, 6]
]

matriz_3x3 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(suma_total_2d_rec(matriz_2x3)) 
print(suma_total_2d_rec(matriz_3x3))  
print(suma_total_2d_rec([]))          
           
print(f"\n{barra_separadora}")

print("\nEJERCICIO # 11\n")

def traspuesta(m):
    if m == []:  
        return []

    filas = len(m)
    columnas = len(m[0])
    

    t = []
    for j in range(columnas):
        fila_t = []
        for i in range(filas):
            fila_t += [m[i][j]] 
        t += [fila_t]
    
    return t


matriz_2x3 = [
    [1, 2, 3],
    [4, 5, 6]
]

matriz_3x3 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(traspuesta(matriz_2x3)) 
print(traspuesta(matriz_3x3))  
print(traspuesta([]))         


