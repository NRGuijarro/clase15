
class Nodo:
    # Nodo para lista enlazada (cola simple).
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None


class Cola:
    # Cola FIFO básica implementada con lista enlazada.
    def __init__(self):
        self.frente = None
        self.final = None
        self._tamanio = 0

    def encolar(self, elemento):
        # Agregar elemento al final de la cola.
        nodo = Nodo(elemento)
        if self.final:
            self.final.siguiente = nodo
        self.final = nodo
        if not self.frente:
            self.frente = nodo
        self._tamanio += 1

    def desencolar(self):
        # Quitar y devolver el elemento del frente.
        if not self.frente:
            raise IndexError('desencolar desde cola vacía')
        valor = self.frente.valor
        self.frente = self.frente.siguiente
        if not self.frente:
            self.final = None
        self._tamanio -= 1
        return valor

    def frente_cola(self):
        # Devolver el elemento del frente sin quitarlo.
        if not self.frente:
            raise IndexError('frente desde cola vacía')
        return self.frente.valor

    def esta_vacia(self):
        # Retorna True si la cola está vacía.
        return self.frente is None

    def tamanio(self):
        # Retorna la cantidad de elementos en la cola.
        return self._tamanio

    def __repr__(self):
        # Representación de la cola para depuración.
        valores = []
        nodo = self.frente
        while nodo:
            valores.append(repr(nodo.valor))
            nodo = nodo.siguiente
        return 'Cola([' + ', '.join(valores) + '] )'


class Proceso:
    # Proceso con tiempo restante para cola circular.
    def __init__(self, pid, tiempo_restante):
        self.pid = pid
        self.tiempo_restante = tiempo_restante

    def __repr__(self):
        # Representación de proceso.
        return f'(pid={self.pid}, t={self.tiempo_restante})'


class ColaCircular:
    # Cola circular para gestión de procesos (Round Robin).
    def __init__(self, capacidad=20):
        self.capacidad = capacidad
        self.cola = [None] * capacidad
        self.inicio = 0
        self.final = 0
        self._tamanio = 0

    def esta_vacia(self):
        return self._tamanio == 0

    def esta_llena(self):
        return self._tamanio == self.capacidad

    def encolar(self, elemento):
        if self.esta_llena():
            raise OverflowError('cola circular llena')
        self.cola[self.final] = elemento
        self.final = (self.final + 1) % self.capacidad
        self._tamanio += 1

    def desencolar(self):
        if self.esta_vacia():
            raise IndexError('desencolar desde cola circular vacía')
        elemento = self.cola[self.inicio]
        self.cola[self.inicio] = None
        self.inicio = (self.inicio + 1) % self.capacidad
        self._tamanio -= 1
        return elemento

    def tamanio(self):
        return self._tamanio

    def estado_cola(self):
        # Devuelve los procesos actuales en orden de atención.
        resultado = []
        idx = self.inicio
        for _ in range(self._tamanio):
            resultado.append(self.cola[idx])
            idx = (idx + 1) % self.capacidad
        return resultado

    def agregar_proceso(self, pid, duracion):
        # Agrega un nuevo proceso con duración inicial.
        self.encolar(Proceso(pid, duracion))

    def round_robin(self, quantum=3):
        # Ejecuta procesos por quantum de tiempo en orden circular.
        print('Inicio Round Robin:')
        paso = 1
        while not self.esta_vacia():
            proceso = self.desencolar()
            print(f'Paso {paso}: Procesando {proceso.pid} por {quantum} unidades (resta {proceso.tiempo_restante})')
            tiempo = min(proceso.tiempo_restante, quantum)
            proceso.tiempo_restante -= tiempo
            if proceso.tiempo_restante > 0:
                self.encolar(proceso)
                print(f'  -> {proceso.pid} no terminó, queda {proceso.tiempo_restante} y vuelve a la cola')
            else:
                print(f'  -> {proceso.pid} finalizó')
            print('  Cola restante:', self.estado_cola())
            paso += 1
        print('Round Robin terminado. No quedan procesos.')


class ColaEmergencias:
    # Cola de prioridad simple para urgencias en hospital.
    def __init__(self):
        self.niveles = {1: Cola(), 2: Cola(), 3: Cola(), 4: Cola(), 5: Cola()}
        self.total = 0

    def agregar_paciente(self, nombre, urgencia):
        # Agrega paciente en nivel de urgencia (1-5).
        if urgencia < 1 or urgencia > 5:
            raise ValueError('nivel de urgencia debe ser entre 1 y 5')
        self.niveles[urgencia].encolar(nombre)
        self.total += 1

    def atender(self):
        # Atiende paciente más urgente disponible (FIFO mismo nivel).
        if self.total == 0:
            raise IndexError('No hay pacientes')
        for nivel in range(1, 6):
            if not self.niveles[nivel].esta_vacia():
                paciente = self.niveles[nivel].desencolar()
                self.total -= 1
                return paciente, nivel
        raise IndexError('No hay pacientes en ninguna cola')

    def mostrar_lista_espera(self):
        # Devuelve estructura de espera por niveles.
        resultado = []
        for nivel in range(1, 6):
            cola_nivel = self.niveles[nivel]
            pacientes = []
            nodo = cola_nivel.frente
            while nodo:
                pacientes.append(nodo.valor)
                nodo = nodo.siguiente
            resultado.append((nivel, pacientes))
        return resultado

    def __repr__(self):
        return '\n'.join([f'Urgencia {nivel}: {pacientes}' for nivel, pacientes in self.mostrar_lista_espera()])


class BancoColas:
    # Simula un sistema de atención bancaria con cola regular y prioritaria.
    def __init__(self):
        self.cola_regular = Cola()
        self.cola_prioridad = Cola()  # premium/adulto mayor

    def llegada_cliente(self, nombre, servicio, categoria):
        # Añade cliente a cola correspondiente.
        cliente = {'nombre': nombre, 'servicio': servicio, 'categoria': categoria}
        if categoria in ['premium', 'adulto_mayor']:
            self.cola_prioridad.encolar(cliente)
        else:
            self.cola_regular.encolar(cliente)

    def atender_cliente(self):
        # Atiende primero cliente priorizado, luego regular.
        if not self.cola_prioridad.esta_vacia():
            return self.cola_prioridad.desencolar()
        if not self.cola_regular.esta_vacia():
            return self.cola_regular.desencolar()
        raise IndexError('No hay clientes en espera')

    def estado(self):
        # Muestra el estado de ambas colas.
        return {
            'prioridad': list(self._cola_a_lista(self.cola_prioridad)),
            'regular': list(self._cola_a_lista(self.cola_regular))
        }

    @staticmethod
    def _cola_a_lista(cola):
        nodo = cola.frente
        while nodo:
            yield nodo.valor
            nodo = nodo.siguiente


if __name__ == '__main__':
    print('=== Problema 1: Cola Básica ===')
    cola = Cola()
    cola.encolar('A')
    cola.encolar('B')
    cola.encolar('C')
    print('Frente:', cola.frente_cola())
    print('Tamaño:', cola.tamanio())
    print('Desencolar:', cola.desencolar())
    print('Estado:', cola)
    print('¿Vacía?', cola.esta_vacia())

    print('\n=== Problema 2: Cola Circular ===')
    cc = ColaCircular(capacidad=10)
    procesos = [('P1', 10), ('P2', 4), ('P3', 7), ('P4', 5), ('P5', 9)]
    for pid, t in procesos:
        cc.agregar_proceso(pid, t)
    cc.round_robin(quantum=3)

    print('\n=== Problema 3: Cola de Prioridad de Emergencias ===')
    emergencias = ColaEmergencias()
    pacientes = [
        ('Ana', 2), ('Juan', 4), ('Luisa', 1), ('Pablo', 3),
        ('Marta', 2), ('Carmen', 5), ('Raul', 1), ('Bea', 3)
    ]
    for nombre, urgencia in pacientes:
        emergencias.agregar_paciente(nombre, urgencia)

    print('Lista de espera:')
    print(emergencias)

    print('Atendiendo...')
    for _ in range(3):
        paciente, nivel = emergencias.atender()
        print(f'Atendido: {paciente} (urgencia {nivel})')
    print('Lista de espera luego de atender 3 pacientes:')
    print(emergencias)

    print('\n=== Problema 4: Banco con cola regular y prioritaria ===')
    banco = BancoColas()
    llegadas = [
        ('Carlos', 'caja', 'regular'),
        ('Sra. Gómez', 'préstamo', 'adulto_mayor'),
        ('Ana', 'consultas', 'premium'),
        ('Luis', 'caja', 'regular'),
        ('María', 'consultas', 'premium')
    ]
    for nombre, servicio, categoria in llegadas:
        banco.llegada_cliente(nombre, servicio, categoria)

    print('Estado inicial:', banco.estado())
    for i in range(5):
        try:
            atendido = banco.atender_cliente()
            print(f'Atendido turno {i+1}:', atendido)
        except IndexError:
            print('No hay más clientes')
    print('Estado final:', banco.estado())
