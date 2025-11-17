# Contrato: init(vals), step() -> {"a": int, "b": int, "swap": bool, "done": bool}

items = [] #Lista a ordenar
n = 0 #Total de elementos a ordenar
i = 0 # elemento que queremos insertar
j = None   #cursor de desplazamiento hacia la izquierda (None = empezar)

def init(vals): #Inicializa y almacena los valores a ordenar en una lista a través del parámetro vals
    global items, n, i, j #Usamos y modificamos variables globales
    items = list(vals) #Almacena Vals en una lista dentro de items
    n = len(items) #almacenamos la longitud de la lista
    i = 1      # común: arrancar en el segundo elemento
    j = None

def step():
    global items, n, i, j
    if i >= n: #si i es igual a n se completó el algoritmo
        return {"done": True}
        
    if j is None: #si j == None, j "vale" None, empieza el desplazamiento
        j = i
        return {"swap": False, "done": False}

    while j > 0 and items[j - 1] > items[j]: #mientras se cumpla la condición hacemos un swap adyacente
        a = j - 1 #utilizamos variables a y b para almacenar los indices de elementos a intercambiar
        b = j
        items[a], items[b] = items[b], items[a]
        j -= 1
        return {"a": a, "b": b, "swap": True, "done": False}

    i += 1 #avanzamos a la siguiente iteración
    j = None #seteamos j nuevamente en None
    return {"a": 0, "b": 0, "swap": False, "done": False} 
