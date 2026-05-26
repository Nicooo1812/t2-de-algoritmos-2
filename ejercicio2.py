def suma_recursiva(lista, pi, pf):
    if len(lista) == 0:
        return 0
    
    if pi < lista[0] < pf:
        return lista[0] + suma_recursiva(lista[1:], pi, pf)
    else:
        return suma_recursiva(lista[1:], pi, pf)
lista = []
n = int(input("¿Cuántos números tendrá la lista?: "))
for i in range(n):
    num = int(input("Ingrese número: "))
    lista.append(num)
pi = int(input("Número inicial PI: "))
pf = int(input("Número final PF: "))

resultado = suma_recursiva(lista, pi, pf)

print("Resultado =", resultado)