
def generador_multiplicativo(a, m, semilla, n):
    
    numeros = []
    x = semilla
    for _ in range(n):
        x = (a * x) % m
        numeros.append(x / m)  
    return numeros

a = 5        
m = 16       
semilla = 3  
n = 10       

numeros = generador_multiplicativo(a, m, semilla, n)

print("Números pseudoaleatorios generados:")
for i, num in enumerate(numeros, 1):
    print(f"{i}: {num}")
