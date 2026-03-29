# Reto 3: Optimización de sistema con estructuras de datos avanzadas
# - Lista enlazada: inventario dinámico de productos.
# - Cola: pedidos en orden de llegada.
# - Pila: historial de operaciones para deshacer.

class Nodo:
    # Nodo para lista enlazada del inventario.
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None


class ListaEnlazada:
    # Implementación de lista enlazada para manejo de inventario.
    def __init__(self):
        self.cabeza = None
        self.tamanio = 0

    def agregar_producto(self, nombre, cantidad):
        # Añade producto al final si no existe, o actualiza cantidad si existe.
        nodo_encontrado = self.buscar_producto(nombre)
        if nodo_encontrado:
            nodo_encontrado.valor['cantidad'] += cantidad
            return f"Producto '{nombre}' actualizado: cantidad={nodo_encontrado.valor['cantidad']}"

        producto = {'nombre': nombre, 'cantidad': cantidad}
        nuevo_nodo = Nodo(producto)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo
        self.tamanio += 1
        return f"Producto '{nombre}' añadido con cantidad={cantidad}"

    def buscar_producto(self, nombre):
        actual = self.cabeza
        while actual:
            if actual.valor['nombre'] == nombre:
                return actual
            actual = actual.siguiente
        return None

    def eliminar_producto(self, nombre):
        anterior = None
        actual = self.cabeza
        while actual:
            if actual.valor['nombre'] == nombre:
                if anterior:
                    anterior.siguiente = actual.siguiente
                else:
                    self.cabeza = actual.siguiente
                self.tamanio -= 1
                return True
            anterior = actual
            actual = actual.siguiente
        return False

    def mostrar_inventario(self):
        inventario = []
        actual = self.cabeza
        while actual:
            inventario.append(dict(actual.valor))
            actual = actual.siguiente
        return inventario


class Pila:
    # Implementación de pila para historial de deshacer.
    def __init__(self):
        self.items = []

    def esta_vacia(self):
        return len(self.items) == 0

    def push(self, elemento):
        self.items.append(elemento)

    def pop(self):
        if self.esta_vacia():
            raise IndexError('pop from empty stack')
        return self.items.pop()

    def top(self):
        if self.esta_vacia():
            return None
        return self.items[-1]


class ColaPedidos:
    # Implementación de cola para procesamiento FIFO de pedidos.
    def __init__(self):
        self.items = []

    def esta_vacia(self):
        return len(self.items) == 0

    def encolar(self, pedido):
        self.items.append(pedido)

    def desencolar(self):
        if self.esta_vacia():
            raise IndexError('desencolar desde cola vacía')
        return self.items.pop(0)

    def mostrar_pedidos(self):
        return list(self.items)


class GestorInventario:
    # Gestor que usa inventario (lista enlazada), pedidos (cola) y undo (pila).
    def __init__(self):
        self.inventario = ListaEnlazada()
        self.pedidos = ColaPedidos()
        self.historial = Pila()

    def registrar_producto(self, nombre, cantidad):
        return self.inventario.agregar_producto(nombre, cantidad)

    def crear_pedido(self, cliente, nombre_producto, cantidad):
        pedido = {'cliente': cliente, 'producto': nombre_producto, 'cantidad': cantidad}
        self.pedidos.encolar(pedido)
        return f"Pedido creado: {pedido}"

    def procesar_pedido(self):
        if self.pedidos.esta_vacia():
            return 'No hay pedidos para procesar.'

        pedido = self.pedidos.desencolar()
        nodo_producto = self.inventario.buscar_producto(pedido['producto'])
        if not nodo_producto:
            return f"Producto '{pedido['producto']}' no encontrado. Pedido cancelado."

        if nodo_producto.valor['cantidad'] < pedido['cantidad']:
            return f"Stock insuficiente para '{pedido['producto']}' en pedido de {pedido['cliente']}."

        # Reducir inventario y almacenar acción para undo.
        nodo_producto.valor['cantidad'] -= pedido['cantidad']
        self.historial.push({'tipo': 'pedido', 'pedido': pedido})
        return f"Pedido procesado para {pedido['cliente']}: {pedido['producto']} x{pedido['cantidad']}"

    def deshacer_ultimo_pedido(self):
        if self.historial.esta_vacia():
            return 'Nada que deshacer.'

        accion = self.historial.pop()
        if accion['tipo'] == 'pedido':
            pedido = accion['pedido']
            nodo_producto = self.inventario.buscar_producto(pedido['producto'])
            if nodo_producto:
                nodo_producto.valor['cantidad'] += pedido['cantidad']
                return f"Deshacer pedido: restaurado '{pedido['producto']}' x{pedido['cantidad']}"
            return f"Producto '{pedido['producto']}' no existe al deshacer." 

        return 'Acción desconocida en historial.'


if __name__ == '__main__':
    gestor = GestorInventario()

    print('--- Inventario inicial ---')
    gestor.registrar_producto('Laptop', 10)
    gestor.registrar_producto('Mouse', 25)
    gestor.registrar_producto('Teclado', 15)
    print(gestor.inventario.mostrar_inventario())

    print('\n--- Creación de pedidos ---')
    print(gestor.crear_pedido('Cliente1', 'Laptop', 2))
    print(gestor.crear_pedido('Cliente2', 'Mouse', 5))
    print(gestor.crear_pedido('Cliente3', 'Teclado', 20))
    print('Pedidos en cola:', gestor.pedidos.mostrar_pedidos())

    print('\n--- Procesar pedidos ---')
    print(gestor.procesar_pedido())
    print(gestor.procesar_pedido())
    print(gestor.procesar_pedido())
    print('Inventario después de procesar:', gestor.inventario.mostrar_inventario())

    print('\n--- Deshacer pedido ---')
    print(gestor.deshacer_ultimo_pedido())
    print('Inventario final:', gestor.inventario.mostrar_inventario())
