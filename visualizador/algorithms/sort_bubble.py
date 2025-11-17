# Contrato: init(vals), step() -> {"a": int, "b": int, "swap": bool, "done": bool}

items = [] #Lista a ordenar
n = 0 #Total de elementos a ordenar
i = 0 #Número de iteración
j = 0 #Elemento a comparar y, de ser necesario, intercambiar

def init(vals): #La funcion init recibe como parámetro, dado por el usuario desde la interfaz gráfica, el valor entero de elementos que almacenaremos en la lista que luego debemos ordenar
    global items, n, i, j #Traemos desde el scope global estos elementos con global para poder modificarlos
    items = list(vals) #almacenamos el valor obtenido en una lista dentro de items
    n = len(items) #obtenemos el total de elementos, la longitud, con len
    i = 0
    j = 0


def step():
    global i, j #Usamos global nuevamente para poder usar y modificar i y j en cada pasada
    if j < n - i - 1: #Necesitamos que j esté dentro del número de posiciones en la liste (n-1) y lo comparamos solo con los elementos que necesitamos porque conocemos una parte ya ordenada de la lista (n-i-1)
        if items[j] > items[j + 1]: #comparamos el elemento en posición j con el de la posición siguiente
            items[j], items[j + 1] = items[j + 1], items[j] ##si se cumple la condición se hace el cambio
            return {"a": j, "b": j + 1, "swap": True, "done": False}
        j = j + 1 #avanzamos una posición para j

    else: #j llegó al final de la lista
        i = i + 1 #avanzamos una pasada 
        j = 0 #reinicializamos j para la próxima iteración
        
    if i >= n - 1: #si i llegó a n-1 es porque completamos las pasadas necesarias.
        return {"done": True} #El algoritmo se completó y la lista debe estar ordenada
    return {"done": False} #Si la condición no se cumple, el algoritmo está incompleto y pasa a la siguiente iteración

