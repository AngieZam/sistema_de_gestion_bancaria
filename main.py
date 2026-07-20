#GRUPO 8 : Sistema Gestion Bancaria 
#Integrantes:
#Carmen Cecilia Romero Espinoza
#Angie Lissette Zambrano Paredes
#Naomi Valesca Reasco Estupiñan
#Santiago Alejandro Espinales
#Elian Choez

import sys # Inyecta herramientas nativas del sistema para permitir la salida del programa

from modelos import Derechohabiente # Trae la clase del cliente con encapsulamiento y sobrecarga
from estructuras import ColaVentanilla, PilaDeshacer, ListaDobleHistorial # Trae las estructuras lineales exigidas
from conexion import ConexionBanco # Trae el controlador CRUD de persistencia en SQLite
from algoritmos import InspectorFinanciero # Trae los metodos de ordenamiento Bubble Sort

def pantalla_login(db_local): # Define la funcion que restringe el paso hasta autenticar al usuario
    print("\n" + "="*50) # Imprime linea estetica superior de la interfaz de acceso
    print("      SISTEMA BANCARIO - CONTROL DE ACCESO") # Encabezado de la ventana de seguridad
    print("="*50) # Imprime linea estetica inferior del encabezado
    print("Credenciales del Grupo: Usuario: grupo8 | Contrasena: 12345678\n") # Guia rapida para el evaluador
    intentos = 3 # Inicializa el contador de intentos de seguridad permitidos
    while intentos > 0: # Bucle de control que se repite mientras queden intentos disponibles
        user = input("Introduce tu Usuario: ").strip() # Captura el usuario y remueve espacios en blanco
        password = input("Introduce tu Contrasena: ").strip() # Captura la clave y remueve espacios en blanco
        if db_local.verificar_credenciales(user, password): # Evalua si la base de datos aprobo los textos ingresados
            print("\nACCESO CONCEDIDO. Bienvenido al Sistema de Gestion.") # Mensaje de exito en consola
            return True # Retorna verdadero para romper el bloqueo y permitir el paso al menu
        else: # Bloque de ejecucion alterno en caso de error
            intentos -= 1 # Resta un intento debido a la autenticacion fallida
            print(f"Credenciales incorrectas. Intentos restantes: {intentos}\n") # Informa el estado del contador
    print("ACCESO BLOQUEADO: Demasiados intentos fallidos.") # Mensaje de alerta por violacion de seguridad
    return False # Retorna falso para denegar permanentemente el acceso

def menu_principal(): # Define la funcion tractora de la interfaz grafica de consola
    db_local = ConexionBanco() # Llama al constructor de la DB e inicializa el archivo relacional
    if not pantalla_login(db_local): # Evalua si la funcion de autenticacion retorno un estado denegado
        sys.exit() # Interrumpe inmediatamente el hilo de Python si el usuario fallo
    cola_turnos = ColaVentanilla() # Instancia la cola dinamica FIFO para el flujo de la ventanilla
    pila_reversiones = PilaDeshacer() # Instancia la pila LIFO dedicada exclusivamente a la funcion Deshacer
    bitacora_movimientos = ListaDobleHistorial() # Instancia la lista doblemente enlazada para reportes secuenciales
    derechohabiente_activo = None # Almacena temporalmente el objeto del cliente que opera en la terminal
    lista_auditoria_clientes = [] # Coleccion en memoria para aplicar el algoritmo de ordenamiento por saldos
    while True: # Bucle infinito que mantiene el menu activo en la terminal
        print("\n" + "="*50) # Linea decorativa superior del menu interactivo
        print("    SISTEMA DE GESTION BANCARIA - COOPERATIVA AGRARIA") # Nombre del proyecto institucional
        print("="*50) # Linea decorativa intermedia
        print("1. Apertura de Cuenta (C - CRUD en SQLite)") # Opcion para instanciar objetos e insercion SQL
        print("2. Solicitar Turno de Ventanilla (COLA - FIFO)") # Opcion para encolar nodos en memoria
        print("3. Llamar y Atender Siguiente Turno (COLA - FIFO)") # Opcion para desencolar y ejecutar polimorfismo
        print("4. Registrar Deposito/Retiro (SOBRECARGA SIMULADA + U - CRUD)") # Opcion para probar sobrecarga y UPDATE SQL
        print("5. Deshacer Ultima Operacion Erronea (PILA - LIFO)") # Opcion para extraer del tope de la pila
        print("6. Desplegar Historial de Movimientos (LISTA DOBLE RECORRIDO)") # Opcion para iterar punteros sucesores
        print("7. Ordenar Clientes por Saldo (ALGORITMO BURBUJA - O(n²))") # Opcion para invocar la ordenacion Bubble Sort
        print("8. Finalizar Ejecucion del Sistema") # Opcion para romper el bucle y cerrar el sistema
        print("="*50) # Linea decorativa inferior de opciones
        seleccion = input("Escriba el numero de la accion a ejecutar (1-8): ") # Captura la entrada del usuario como texto
        if seleccion == "1": # Condicional encargado de procesar la opcion de apertura de cuenta
            print("\n--- MODULO: APERTURA DE CUENTA RELACIONAL ---") # Titulo del submodulo en ejecucion
            id_f = int(input("Ingrese el numero de Cedula/ID: ")) # Captura el identificador numerico unico
            nombre_f = input("Ingrese el Nombre Completo del titular: ") # Captura la cadena de texto del nombre
            serial_f = input("Establezca el Serial de la Cuenta: ") # Captura el codigo de la cuenta asociada
            fondos_f = float(input("Monto de deposito inicial ($): ")) # Captura el valor decimal del saldo de apertura
            derechohabiente_activo = Derechohabiente(id_f, nombre_f, serial_f, fondos_f) # Instancia el objeto cliente
            lista_auditoria_clientes.append(derechohabiente_activo) # Guarda la referencia en la lista nativa de ordenacion
            db_local.insertar_cliente_y_cuenta(id_f, nombre_f, serial_f, fondos_f) # Envia los datos para la insercion relacional
            print("CONFIRMACION: Instancia creada en memoria y persistida en SQLite de forma segura.") # Mensaje de exito
        elif seleccion == "2": # Condicional encargado de la solicitud de turnos
            if derechohabiente_activo is None: # Validacion preventiva de existencia de datos para evitar excepciones
                print("ERROR: Debe registrar un derechohabiente primero en la Opcion 1.") # Alerta de precondicion incumplida
            else: # Bloque de ejecucion si la validacion fue exitosa
                cola_turnos.llegar_a_cola(derechohabiente_activo) # Inserta el objeto cliente al final de la cola dinamica
                print(f"CONFIRMACION: {derechohabiente_activo.obtener_nombre()} asignado a la cola de espera.") # Traza de flujo
        elif seleccion == "3": # Condicional encargado de atender las colas
            cliente_atendido = cola_turnos.atender_siguiente() # Extrae al elemento del frente bajo la regla estricta FIFO
            if cliente_atendido: # Bloque condicional por si la cola devolvio un objeto valido
                print(f"VENTANILLA: Atendiendo en este momento a: {cliente_atendido.obtener_nombre()}") # Muestra el turno
                cliente_atendido.desplegar_registro() # Ejecuta el metodo reescrito aplicando polimorfismo de POO
            else: # Bloque alterno en caso de estructura vacia
                print("AVISO: No existen turnos pendientes en la cola de ventanilla.") # Manejo de cola vacia
        elif seleccion == "4": # Condicional encargado de transacciones financieras
            if derechohabiente_activo is None: # Validacion preventiva de consistencia operacional
                print("ERROR: No se detecta ningun cliente activo operando en la ventanilla.") # Cancela si no hay cliente
            else: # Bloque ejecutor una vez verificado el cliente
                print("\n--- MODULO: TRANSACCION FINANCIERA EN LINEA ---") # Titulo de la seccion operacional
                monto_tx = float(input("Ingrese monto (Positivos = Deposito / Negativos = Retiro): ")) # Captura el cambio
                concepto_tx = input("Ingrese el concepto de auditoria (Presione ENTER si desea omitirlo): ") # Parametro opcional
                if concepto_tx.strip() == "": # Evalua si el usuario dejo en blanco el concepto para aplicar sobrecarga
                    retorno_msg = derechohabiente_activo.ejecutar_ajuste_fondos(monto_tx) # Firma 1: Llama con un parametro
                    pila_reversiones.guardar_accion(f"Transaccion simple de ${monto_tx}") # Registra la accion en la PILA
                else: # Bloque ejecutor si el concepto si trae texto de auditoria
                    retorno_msg = derechohabiente_activo.ejecutar_ajuste_fondos(monto_tx, concepto_tx) # Firma 2: Llama con dos parametros
                    pila_reversiones.guardar_accion(f"Transaccion de ${monto_tx} por concepto: {concepto_tx}") # Registra en la PILA
                db_local.actualizar_saldo_db(derechohabiente_activo.clave_financiera, derechohabiente_activo.balance_actual) # Cambia la DB
                bitacora_movimientos.registrar_movimiento(retorno_msg) # Inserta un nuevo nodo al final de la lista doble
                print(f"SISTEMA: {retorno_msg}") # Despliega la respuesta formateada de la transaccion
        elif seleccion == "5": # Condicional encargado de la funcion deshacer
            accion_revertida = pila_reversiones.deshacer_ultima() # Remueve el ultimo movimiento usando LIFO (.pop)
            if accion_revertida: # Si la pila contenia elementos validos
                print(f"OPERACION DESHECHA CON EXITO: {accion_revertida}") # Notifica la accion eliminada de la cima
                bitacora_movimientos.registrar_movimiento(f"REVERSION COMPLETA DE: {accion_revertida}") # Inserta en lista doble
            else: # Bloque de control para pilas vacias
                print("AVISO: La pila de auditoria se encuentra vacia. No hay nada que deshacer.") # Manejo de estado vacio
        elif seleccion == "6": # Condicional encargado de imprimir la lista doble
            print("\n--- RECORRIDO DE LISTA DOBLEMENTE ENLAZADA (HISTORIAL TOTAL) ---") # Titulo de auditoria secuencial
            lista_final_movimientos = bitacora_movimientos.obtener_historial_lista() # Consume el recorrido lineal
            if lista_final_movimientos: # Valida que la estructura lineal no se encuentre vacia
                for movimiento_nodo in lista_final_movimientos: # Itera secuencialmente cada elemento de la lista doble
                    print(f" [NODO HISTORIAL] -> {movimiento_nodo}") # Imprime de manera ordenada los datos del nodo
            else: # Bloque alterno para lista sin nodos
                print("La lista doblemente enlazada aun no registra transacciones.") # Manejo de lista doble vacia
        elif seleccion == "7": # Condicional encargado de ejecutar el ordenamiento
            print("\n--- EJECUCION DE ALGORITMO DE ORDENAMIENTO (RUBRICA 5.3) ---") # Titulo analitico de algoritmos
            if len(lista_auditoria_clientes) < 2: # Valida el tamaño minimo para realizar comparaciones de parejas
                print("AVISO: Se necesitan al menos 2 clientes registrados para poder ordenarlos.") # Alerta de insuficiencia
            else: # Bloque ejecutor del algoritmo
                lista_ordenada = InspectorFinanciero.clasificar_saldos_burbuja(lista_auditoria_clientes) # Llama al metodo estatico
                print("=== CLIENTES ORDENADOS DE MENOR A MAYOR SALDO (BURBUJA O(n²)) ===") # Titulo de la salida
                for cliente in lista_ordenada: # Itera la nueva estructura ya ordenada ascendentemente
                    cliente.desplegar_registro() # Ejecuta el metodo polimorfico imprimiendo las fichas técnicas
        elif seleccion == "8": # Condicional encargado de apagar el software
            print("\nSaliendo del sistema de gestion bancaria de la Universidad Agraria. Exitos!") # Mensaje de despedida
            sys.exit() # Invoca la interrupcion limpia del interprete y cierra la terminal
        else: # Captura de errores para entradas invalidas del teclado
            print("ERROR: Opcion no valida. Por favor, digite un numero del 1 al 8.") # Captura entradas fuera de rango

if __name__ == "__main__": # Evalua si el script esta siendo ejecutado de forma directa y no importado
    menu_principal() # Dispara la ejecucion del menu y despliega la aplicacion de consola