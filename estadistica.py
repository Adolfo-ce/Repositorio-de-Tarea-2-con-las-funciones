def promedio(lista):
    suma= 0
    for x in lista:
        suma+= x
    return suma/ len(lista)


def mediana(lista):
    datos= sorted(lista)
    n= len(datos)

    if n %2== 0:
        return (datos[n//2 - 1] + datos[n//2]) / 2
    else:
        return datos[n//2]


def moda(lista):
    c= {}

    for x in lista:
        if x in c:
            c[x] += 1
        else:
            c[x] = 1

    max_frec= 0
    v_moda= None

    for clave in c:
        if c[clave]> max_frec:
            max_frec= c[clave]
            v_moda= clave

    return v_moda


def d_estandar(lista):
    m= promedio(lista)
    suma= 0

    for x in lista:
        suma+= (x - m)** 2

    return (suma/ len(lista))** 0.5


def percentil(lista, p):
    datos= sorted(lista)
    k= int((p / 100)* (len(datos) - 1))
    return datos[k]


def r_inter(lista):
    q1= percentil(lista, 25)
    q3= percentil(lista, 75)
    return q3- q1
