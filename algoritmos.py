# ==============================================================================
# SECCIÓN DE OPTIMIZACIÓN: ALGORITMOS DE ORDENAMIENTO Y BÚSQUEDA (RÚBRICA 5.3)
# ==============================================================================

class InspectorFinanciero: # Define la clase encargada de agrupar los metodos analiticos del sistema

    @staticmethod # Define un metodo estatico para no necesitar instanciar la clase en memoria
    def clasificar_saldos_burbuja(coleccion_objetos): # Recibe la lista de objetos Derechohabiente a ordenar
        limite_elementos = len(coleccion_objetos) # Obtiene la cantidad o tamaño total de la lista de clientes
        for pasada in range(limite_elementos - 1): # Bucle externo: Controla cuantas pasadas se le daran a la coleccion
            for posicion in range(0, limite_elementos - pasada - 1): # Bucle interno: Realiza las comparaciones adyacentes
                if coleccion_objetos[posicion].balance_actual > coleccion_objetos[posicion + 1].balance_actual: # Compara balances
                    coleccion_objetos[posicion], coleccion_objetos[posicion + 1] = coleccion_objetos[posicion + 1], coleccion_objetos[posicion] # Intercambio swap
        return coleccion_objetos # Retorna la lista de objetos ya ordenada por saldos de forma ascendente

    @staticmethod # Define un metodo estatico para buscar de forma directa sin instanciar la clase
    def localizar_cedula_binario(vector_claves, clave_buscada): # Recibe un arreglo de IDs ordenados y el ID a buscar
        punto_inicial = 0 # Inicializa el puntero de control en el extremo izquierdo del arreglo
        punto_final = len(vector_claves) - 1 # Inicializa el puntero de control en el extremo derecho del arreglo
        while punto_inicial <= punto_final: # Ciclo de division que corre mientras queden elementos por revisar
            punto_medio = (punto_inicial + punto_final) // 2 # Divide el espacio de busqueda calculando la mitad exacta
            if vector_claves[punto_medio] == clave_buscada: # CASO EXITO: Evalua si el punto medio es igual al objetivo
                return punto_medio # Retorna la posicion exacta o indice donde fue hallado el cliente
            elif vector_claves[punto_medio] < clave_buscada: # CASO IZQUIERDA: Evalua si el valor medio es menor al buscado
                punto_inicial = punto_medio + 1 # Desplaza el limite inicial hacia la mitad derecha del arreglo
            else: # CASO DERECHA: Entra aqui si el valor del medio es mayor al valor buscado
                punto_final = punto_medio - 1 # Desplaza el limite final hacia la mitad izquierda del arreglo
        return -1 # Retorna -1 indicando que el ciclo termino y el cliente no existe en la lista