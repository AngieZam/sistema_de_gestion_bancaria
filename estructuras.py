# ==============================================================================
# SECCIÓN DE ESTRUCTURAS LINEALES DINÁMICAS (PILA, COLA Y LISTA DOBLE)[cite: 1]
# ==============================================================================

# 1. COLA: Control de turnos de atención bajo la regla estricta FIFO[cite: 1]
class ColaVentanilla:
    def __init__(self): # Constructor de la estructura cola
        self.vector_espera = [] # Inicializa una lista vacía dedicada a almacenar los turnos

    def llegar_a_cola(self, usuario): # Método para insertar un cliente al final de la cola
        self.vector_espera.append(usuario) # Agrega el objeto al extremo final del vector

    def atender_siguiente(self): # Método para remover al primer elemento (Regla FIFO)[cite: 1]
        if len(self.vector_espera) > 0: # Validación: verifica si existen elementos en la cola
            return self.vector_espera.pop(0) # Remueve y retorna el índice 0: el PRIMERO en llegar[cite: 1]
        return None # Retorna vacío si no hay nadie en la fila

# 2. PILA: Control de reversiones y almacenamiento secuencial LIFO[cite: 1]
class PilaDeshacer:
    def __init__(self): # Constructor de la estructura pila
        self.pila_auditoria = [] # Inicializa la lista que funcionará como el tope de la pila

    def guardar_accion(self, cadena_operacion): # Método Push: apila un elemento en el tope[cite: 1]
        self.pila_auditoria.append(cadena_operacion) # Añade la descripción arriba de los demás elementos

    def deshacer_ultima(self): # Método Pop: remueve el elemento del tope (Regla LIFO)[cite: 1]
        if len(self.pila_auditoria) > 0: # Validación: verifica si la pila contiene registros
            return self.pila_auditoria.pop() # Remueve y retorna el ÚLTIMO elemento en entrar[cite: 1]
        return None # Retorna vacío si no hay operaciones que revertir

# 3. LISTA DOBLEMENTE ENLAZADA: Modelado de Nodos Primitivos para el Historial[cite: 1]
class NodoMovimiento: # Clase que representa la unidad básica (Nodo) de la lista doble
    def __init__(self, datos_texto): # Constructor del nodo
        self.contenido = datos_texto # Almacena la descripción de la transacción efectuada
        self.sucesor = None # Puntero lógico que apunta al nodo Siguiente
        self.antecesor = None # Puntero lógico que apunta al nodo Anterior

class ListaDobleHistorial: # Clase que administra la cadena de nodos dobles
    def __init__(self): # Constructor de la lista enlazada
        self.cabeza = None # Puntero que marca el inicio de la lista doble
        self.cola = None # Puntero que marca el final de la lista doble

    def registrar_movimiento(self, texto_accion): # Inserta un nuevo nodo al final de la lista
        nuevo_eslabon = NodoMovimiento(texto_accion) # Instancia un nodo con el texto recibido
        if self.cabeza is None: # Caso 1: Si la lista se encuentra completamente vacía
            self.cabeza = nuevo_eslabon # El nuevo nodo se convierte en el primero
            self.cola = nuevo_eslabon # El nuevo nodo también se convierte en el último
        else: # Caso 2: Si la lista ya posee elementos enlazados
            self.cola.sucesor = nuevo_eslabon # El último nodo actual apunta hacia el nuevo
            nuevo_eslabon.antecesor = self.cola # El nuevo nodo apunta hacia atrás al viejo último
            self.cola = nuevo_eslabon # El puntero de la cola se actualiza al nuevo nodo final

    def obtener_historial_lista(self): # Recorrido secuencial hacia adelante para lectura de datos
        coleccion_lineal = [] # Arreglo temporal para almacenar la información limpia
        nodo_actual = self.cabeza # Inicializa el recorrido desde el nodo cabeza (Inicio)
        while nodo_actual is not None: # Ciclo que se ejecuta hasta llegar al final de la lista
            coleccion_lineal.append(nodo_actual.contenido) # Extrae el texto del nodo y lo guarda
            nodo_actual = nodo_actual.sucesor # Modifica el puntero para saltar al nodo Siguiente
        return coleccion_lineal # Retorna la colección estructurada al menú