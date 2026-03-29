# Proyecto de Colas en Python

Este repositorio incluye la implementación de estructuras de datos basadas en colas para cuatro problemas reales. Aquí se presenta el análisis comparativo requerido y un resumen de las implementaciones sugeridas.

---

## 1. Cola Básica (Linked List)

### Clase propuesta: `Cola`

- Representación: lista enlazada simple (nodos con `valor` y `siguiente`).
- Métodos:
  - `enqueue(elemento)` agrega al final (cola).
  - `dequeue()` elimina y retorna el frente.
  - `front()` retorna el frente sin eliminar.
  - `is_empty()` True/False.
  - `size()` retorna conteo.

### Ejemplo de uso:

```python
cola = Cola()
cola.enqueue(10)
cola.enqueue(20)
print(cola.front())  # 10
print(cola.dequeue())  # 10
print(cola.is_empty())  # False
print(cola.size())  # 1
```

---

## 2. Cola Circular para Gestión de Procesos

### Clase propuesta: `ColaCircular`

- Representación: arreglo circular con índices `inicio`, `fin` y capacidad dinámica/estática.
- Se almacenan procesos (id, tiempo_restante).
- `add_proceso(id, duracion)`.
- `round_robin(quantum=3)` ejecuta procesos en turnos, reduce tiempo y reingresa si no termina.
- Método extra `estado_cola()` para ver procesos pendientes.

### Ejemplo de simulación con 5 procesos:

```python
cc = ColaCircular() 
for i, t in enumerate([10, 4, 7, 5, 9], start=1):
    cc.add_proceso(f"P{i}", t)

cc.round_robin(quantum=3)
```

Salida esperada:
- Después de cada ciclo se muestra `[(P2,1), (P3,4), ...]`, etc.

---

## 3. Cola de Prioridad para Emergencias

### Clase propuesta: `ColaEmergencias`

- Representación interna: lista de 5 subcolas (niveles 1-5) o heap con orden `(prioridad, tiempo_llegada)`.
- `agregar_paciente(nombre, urgencia)`.
- `atender()` extrae el nivel más urgente con FIFO entre igual urgencia.
- `mostrar_lista_espera()` imprime cada nivel en orden.

### Demo con 8 pacientes:

```python
emergencias = ColaEmergencias()
pacientes = [
    ("Ana",2), ("Juan",4), ("Luisa",1), ("Pablo",3),
    ("Marta",2), ("Carmen",5), ("Raul",1), ("Bea",3)
]
for nombre, urg in pacientes:
    emergencias.agregar_paciente(nombre, urg)

emergencias.mostrar_lista_espera()
print(emergencias.atender())  # Luisa
print(emergencias.atender())  # Raul
```

---

## 4. Aplicación Real (Opción C: Banco)

### Solución propuesta: `BancoColas` con dos tipos de cola

- `ColaSimple` para clientes regulares (caja, consultas, préstamos).
- `ColaPrioridad` para clientes premium y adultos mayores.
- Mecanismo de `atender_cliente()` que siempre atiende primero la cola prioritaria, luego la regular.
- Rotación de servicios por áreas y reparto de agentes.

### Funcionamiento resumido:

1. Llegada de cliente -> se encola en `cola_premium` o `cola_regular` según su `tipo`.
2. Atención:
   - Si `cola_premium` no vacía: `dequeue` premium.
   - Si vacía: `dequeue` regular.
3. Para evitar abandono, se puede implementar envejecimiento (incrementar prioridad con el tiempo).

### Ejemplo de flujo:

```python
banco = BancoColas()
banco.llegada_cliente("Carlos", "caja", "regular")
banco.llegada_cliente("Sra. Gómez", "préstamo", "adulto_mayor")
banco.llegada_cliente("Ana", "consultas", "premium")

banco.atender_cliente()  # Ana (premium)
banco.atender_cliente()  # Sra. Gómez (adulto mayor)
```

---

## 5. Reto 3: Inventario con estructuras de datos avanzadas

### Archivo: `reto3_inventario.py`

- Lista enlazada (`ListaEnlazada`) para inventario dinámico.
- Cola (`ColaPedidos`) para pedidos FIFO.
- Pila (`Pila`) para historial/undo de último pedido procesado.
- `GestorInventario` con métodos:
  - `registrar_producto(nombre, cantidad)`
  - `crear_pedido(cliente, producto, cantidad)`
  - `procesar_pedido()`
  - `deshacer_ultimo_pedido()`

### Instrucciones de ejecución:

```bash
python reto3_inventario.py
```

### Funcionalidades implementadas:

1. Cargar productos al inventario.
2. Crear pedidos y encolarlos.
3. Procesar pedidos en orden FIFO (unque el producto no tenga stock se descarta con mensaje).
4. Deshacer el último pedido procesado, restaurando stock.

### Justificación de las estructuras de datos:

- Lista enlazada: permite agregar/borrar productos sin realocar un arreglo completo.
- Cola: asegura orden de llegada de pedidos (politica FIFO) y evita que pedidos más nuevos se procesen antes.
- Pila: para deshacer últimos cambios de inventario (historial LIFO), ideal en rollback.
