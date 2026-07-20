# ==============================================================================
# SECCIÓN MATRICIAL: CONTROL DE ABSTRACCIÓN, HERENCIA Y PRIVACIDAD EN DATOS
# ==============================================================================

from abc import ABC, abstractmethod # Inyección de librerías para el esquema abstracto (Interfaces)

class ProtocoloReporte(ABC): # Definición de la clase abstracta regulatoria
    
    @abstractmethod # Restricción obligatoria: toda subclase debe implementar este bloque
    def desplegar_registro(self): # Declaración formal del método sin lógica interna
        pass # Marcador de posición estándar exigido por la sintaxis de Python

class EntidadBase(ProtocoloReporte): # Construcción de la superclase del sistema bancario
    
    def __init__(self, matricula_fiscal, denominacion_oficial): # Inicializador de los elementos base de la clase padre
        self.__codigo_verificador = matricula_fiscal # ENCAPSULAMIENTO: Atributo estrictamente PRIVADO para la cedula
        self.__nombre_titular = denominacion_oficial # ENCAPSULAMIENTO: Ocultamiento privado del nombre del cliente

    def obtener_codigo(self): # GETTER: Extracción controlada del identificador
        return self.__codigo_verificador # Retorno seguro del valor de la variable privada a capas externas

    def modificar_codigo(self, nuevo_codigo): # SETTER: Modificación controlada de la clave o cedula
        self.__codigo_verificador = nuevo_codigo # Sobrescribe el valor privado de forma interna con validacion

    def obtener_nombre(self): # GETTER: Consulta segura de la denominación o nombre del usuario
        return self.__nombre_titular # Retorno de la cadena privada de texto hacia el exterior

    def modificar_nombre(self, nueva_denominacion): # SETTER: Actualización de la identidad del derechohabiente
        self.__nombre_titular = nueva_denominacion # Guarda el nuevo registro de texto en el atributo privado

class Derechohabiente(EntidadBase): # HERENCIA: Hereda de manera directa toda la lógica de EntidadBase
    
    def __init__(self, matricula_fiscal, denominacion_oficial, serial_producto, fondos_iniciales=0.0): # Inicializador de la entidad hija
        super().__init__(matricula_fiscal, denominacion_oficial) # HERENCIA: Enlace estricto al constructor del padre
        self.clave_financiera = serial_producto # Variable pública: Número identificador de la cuenta del banco
        self.balance_actual = fondos_iniciales # Variable pública: Fondos económicos de la cuenta de ahorros

    def ejecutar_ajuste_fondos(self, cantidad_dinero, referencia_auditoria=None): # Un solo método con dos firmas lógicas simuladas
        if referencia_auditoria is None: # Evaluación de flujo para determinar los parámetros recibidos
            self.balance_actual += cantidad_dinero # Modificación matemática simple del balance financiero actual
            return f"Balance modificado en ${cantidad_dinero} de forma regular." # Mensaje de retorno simple de transaccion
        else: # Bifurcación si el operador añade una justificación por texto
            self.balance_actual += cantidad_dinero # Modificación matemática del balance incluyendo auditoria
            return f"Balance modificado en ${cantidad_dinero}. Motivo de auditoría: {referencia_auditoria}." # Mensaje detallado

    def desplegar_registro(self): # POLIMORFISMO: Implementación y reescritura del método obligatorio de la interfaz
        print(f"CEDULA: {self.obtener_codigo()} | TITULAR: {self.obtener_nombre()} | CUENTA: {self.clave_financiera} | TOTAL: ${self.balance_actual}") # Imprime la ficha consumiendo getters del padre