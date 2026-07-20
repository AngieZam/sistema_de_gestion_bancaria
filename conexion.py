import sqlite3 # Inyecta el motor nativo de SQLite para la base de datos relacional

class ConexionBanco: # Define la clase controladora encargada de gestionar el archivo de datos
    def __init__(self): # Constructor de la clase que inicializa de inmediato las propiedades
        self.conexion = sqlite3.connect('banco.db') # Abre o crea la conexion fisica con el archivo 'banco.db'
        self.cursor = self.conexion.cursor() # Crea el cursor para poder mandar comandos SQL relacionales
        self.crear_tablas() # Lanza la rutina de configuracion inicial de las estructuras SQL

    def crear_tablas(self): # Metodo interno encargado del lenguaje de definicion de datos DDL
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS clientes_maestro (
                id_cliente INTEGER PRIMARY KEY,
                nombre TEXT NOT NULL,
                serial_cuenta TEXT NOT NULL,
                saldo REAL NOT NULL
            )
        ''') # Ejecuta la sentencia SQL para fabricar la tabla de clientes (C de CRUD)
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios_sistema (
                usuario TEXT PRIMARY KEY,
                contrasena TEXT NOT NULL
            )
        ''') # Ejecuta la sentencia SQL para fabricar la tabla del login obligatorio
        self.conexion.commit() # Fuerza el guardado de la estructura de tablas directamente en el disco
        self.cursor.execute("SELECT COUNT(*) FROM usuarios_sistema") # Cuenta los registros de usuarios para evitar duplicados
        if self.cursor.fetchone()[0] == 0: # Evalua si el resultado de la cuenta es exactamente cero registros
            self.cursor.execute(
                "INSERT INTO usuarios_sistema (usuario, contrasena) VALUES (?, ?)", 
                ("grupo8", "12345678")
            ) # Inyecta por primera vez los datos quemados de acceso del grupo estudiantil
            self.conexion.commit() # Registra de forma definitiva al usuario en el archivo relacional

    def verificar_credenciales(self, usuario, contrasena): # Funcion de autenticacion que valida el acceso al menu
        self.cursor.execute(
            "SELECT * FROM usuarios_sistema WHERE usuario = ? AND contrasena = ?", 
            (usuario, contrasena)
        ) # Corre una consulta de seleccion filtrando estrictamente por las dos entradas
        return self.cursor.fetchone() is not None # Evalua si el resultado no es vacio para dar True o False

    def insertar_cliente_y_cuenta(self, id_cliente, nombre, serial_cuenta, saldo): # Guarda un cliente nuevo
        self.cursor.execute(
            "INSERT OR REPLACE INTO clientes_maestro (id_cliente, nombre, serial_cuenta, saldo) VALUES (?, ?, ?, ?)",
            (id_cliente, nombre, serial_cuenta, saldo)
        ) # Corre un comando de insercion con los datos creados en la consola
        self.conexion.commit() # Asegura que la transaccion de guardado impacte de forma permanente

    def actualizar_saldo_db(self, id_cliente, nuevo_saldo): # Metodo para modificar balances financieros (U de CRUD)
        self.cursor.execute(
            "UPDATE clientes_maestro SET saldo = ? WHERE id_cliente = ?",
            (nuevo_saldo, id_cliente)
        ) # Ejecuta una sentencia de actualizacion filtrando por la cedula activa
        self.conexion.commit() # Consolida el nuevo saldo en el archivo para evitar perdida de datos