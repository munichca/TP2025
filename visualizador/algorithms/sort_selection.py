# Contrato: init(vals), step() -> {"a": int, "b": int, "swap": bool, "done": bool}

items = [] #Lista a ordenar
n = 0 #Total de elementos a ordenar
i = 0          # cabeza de la parte no ordenada
j = 0          # cursor que recorre y busca el mínimo
min_idx = 0    # índice del mínimo de la pasada actual
fase = "buscar"  # "buscar" | "swap"

def init(vals):
    global items, n, i, j, min_idx, fase
    items = list(vals)
    n = len(items)
    i = 0
    j = i + 1
    min_idx = i
    fase = "buscar"

def step():
    global items, n, i, j, min_idx, fase

    if i >= n-1: # n es el len de los elementos que se crean, para comparar con el último elemento de una lista usamos len-1
        return {"done": True}
    
    #fase buscar
    if fase == "buscar":
        if j < n: #j tiene que estar dentro del número de elementos a ordenar
            j_actual = j
            if items[j] < items[min_idx]:
                min_idx = j
            j += 1
            return {"a": min_idx, "b": j_actual, "swap": False, "done": False}

        else: #una vez que ya buscamos y tenemos el mínimo cambiamos fase a "swap"
             fase = "swap"

    #fase swap
    if fase == "swap":
        minimo =  min_idx #necesitamos esta variable para guardar el valor del minimo en cada iteración y poder hacer el cambio
        swapped = False #y esta otra para guardar el estado del cambio
        
        if minimo != i:
            items[i], items[minimo] = items[minimo], items[i] #efectuamos el cambio
            swapped = True

        i += 1             
        j = i + 1
        min_idx = i
        fase = "buscar" #volvemos a setear fase buscar
        return {"a": i-1, "b": minimo, "swap": swapped, "done": False}
    
    if i >= n-1: #si i llegó al final el algoritmo está completo
        return {"done": True}
