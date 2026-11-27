# ====================================
# Actividad Formativa 4: Sistema de Gestión de Inventarios
# Polimorfismo, clases abstractas e interfaces en Python
# ====================================

from abc import ABC, abstractmethod


# ====================================
# INTERFAZ (Contrato de comportamiento)
# Define métodos que las clases inventariables deben implementar.
# ====================================
class IInventariable(ABC):
    @abstractmethod
    def calcular_valor_inventario(self):
        """Método de interfaz para calcular el valor total del stock."""
        pass


# ====================================
# CLASE ABSTRACTA BASE (Superclase)
# Define los atributos y métodos comunes (nombre, precio, stock)
# que serán heredados por las subclases. No se instancia directamente.
# ====================================
class Producto(ABC):
    def __init__(self, nombre, precio, stock):
        if precio < 0 or stock < 0:
            raise ValueError("El precio y el stock no pueden ser negativos.")
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def mostrar_detalles(self):
        """Método concreto heredado y reutilizado por las subclases."""
        print("Producto: ", self.nombre, " | Precio: ", self.precio, " | Stock: ", self.stock)

    @abstractmethod
    def resumen_inventario(self):
        """Método abstracto que cada subclase implementa de forma polimórfica."""
        pass


# ====================================
# CLASE DERIVADA 1 (Subclase)
# Hereda de 'Producto' e implementa 'IInventariable'.
# ====================================
class Electrodomestico(Producto, IInventariable):
    def __init__(self, nombre, precio, stock, consumo_watts):
        """super().__init__() reutiliza el constructor de la clase abstracta base."""
        super().__init__(nombre, precio, stock)
        """Atributo único y exclusivo de esta subclase."""
        self.consumo_watts = consumo_watts

    def verificar_energia(self):
        """Método exclusivo de la subclase Electrodomestico."""
        print("El aparato ", self.nombre, " consume ", self.consumo_watts, "W.")

    def calcular_valor_inventario(self):
        """Implementación de la interfaz IInventariable para electrodomésticos."""
        return self.precio * self.stock

    def resumen_inventario(self):
        """Polimorfismo: muestra el resumen propio de un electrodoméstico."""
        print(
            "[Electrodomestico] ", self.nombre,
            " | Consumo: ", self.consumo_watts, "W",
            " | Valor en inventario: $", self.calcular_valor_inventario()
        )


# ====================================
# CLASE DERIVADA 2 (Subclase)
# Hereda de 'Producto' e implementa 'IInventariable'.
# ====================================
class Ropa(Producto, IInventariable):
    def __init__(self, nombre, precio, stock, talla, material):
        """Herencia de atributos generales llamando a la clase base."""
        super().__init__(nombre, precio, stock)
        """Atributos exclusivos de la subclase Ropa."""
        self.talla = talla
        self.material = material

    def mostrar_etiqueta(self):
        """Método exclusivo de la subclase Ropa."""
        print("Prenda ", self.nombre, " - Talla: ", self.talla, ", Material: ", self.material, ".")

    def calcular_valor_inventario(self):
        """Implementación de la interfaz IInventariable para ropa."""
        return self.precio * self.stock

    def resumen_inventario(self):
        """Polimorfismo: muestra el resumen propio de una prenda."""
        print(
            "[Ropa] ", self.nombre,
            " | Talla: ", self.talla,
            " | Material: ", self.material,
            " | Valor en inventario: $", self.calcular_valor_inventario()
        )


# ====================================
# CLASE DERIVADA 3 (Subclase)
# Tercera clase derivada para ampliar el inventario con polimorfismo.
# ====================================
class Alimento(Producto, IInventariable):
    def __init__(self, nombre, precio, stock, caducidad):
        """Herencia de atributos generales llamando a la clase base."""
        super().__init__(nombre, precio, stock)
        """Atributo exclusivo de la subclase Alimento."""
        self.caducidad = caducidad

    def verificar_caducidad(self):
        """Método exclusivo de la subclase Alimento."""
        print("El alimento ", self.nombre, " caduca el: ", self.caducidad)

    def calcular_valor_inventario(self):
        """Implementación de la interfaz IInventariable para alimentos."""
        return self.precio * self.stock

    def resumen_inventario(self):
        """Polimorfismo: muestra el resumen propio de un alimento."""
        print(
            "[Alimento] ", self.nombre,
            " | Caducidad: ", self.caducidad,
            " | Valor en inventario: $", self.calcular_valor_inventario()
        )


# ====================================
# PROGRAMA PRINCIPAL
# Instancia objetos de las clases derivadas, prueba métodos exclusivos
# y demuestra el polimorfismo en el inventario.
# ====================================
if __name__ == "__main__":
    print("=== PRUEBA DE POLIMORFISMO E INVENTARIO ===\n")

    """Instanciación de objetos de las clases derivadas."""
    tv = Electrodomestico("Pantalla Smart TV", 8500, 10, 120)
    tv.mostrar_detalles()  # Método heredado de la clase abstracta Producto
    tv.verificar_energia()  # Método exclusivo de Electrodomestico

    print("-" * 50)

    camisa = Ropa("Camisa Casual", 450, 25, "L", "Algodon")
    camisa.mostrar_detalles()  # Método heredado de la clase abstracta Producto
    camisa.mostrar_etiqueta()  # Método exclusivo de Ropa

    print("-" * 50)

    cafe = Alimento("Cafe Molido", 180, 15, "12/2026")
    cafe.mostrar_detalles()  # Método heredado de la clase abstracta Producto
    cafe.verificar_caducidad()  # Método exclusivo de Alimento

    print("\n" + "=" * 50)
    print("=== RECORRIDO POLIMÓRFICO DEL INVENTARIO ===")
    print("=" * 50)

    """Lista polimórfica que agrupa distintos tipos de productos."""
    inventario = [tv, camisa, cafe]

    valor_total_general = 0
    for item in inventario:
        # Mismo método llamado en distintos tipos de objetos (polimorfismo)
        item.resumen_inventario()
        valor_total_general += item.calcular_valor_inventario()

    print("-" * 50)
    print("Valor total del inventario: $", valor_total_general)

    """Prueba de depuración / validación de datos inválidos."""
    print("\n=== PRUEBA DE VALIDACIÓN DE ERRORES ===")
    try:
        producto_invalido = Ropa("Pantalon", -100, 5, "38", "Mezclilla")
    except ValueError as error:
        print("Error controlado correctamente: ", error)