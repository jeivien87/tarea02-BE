# linked_list.py
# Lista enlazada simple para guardar pedidos.
# Cada nodo tiene un pedido y una referencia al siguiente nodo.

class NodoPedido:
    def __init__(self, pedido):
        self.pedido = pedido
        self.siguiente = None


class ListaPedidos:
    def __init__(self):
        self.cabeza = None

    def agregar(self, pedido):
        nuevo = NodoPedido(pedido)

        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza

            while actual.siguiente is not None:
                actual = actual.siguiente

            actual.siguiente = nuevo

    def buscar(self, id_pedido):
        actual = self.cabeza

        while actual is not None:
            if actual.pedido["id"] == id_pedido:
                return actual.pedido
            actual = actual.siguiente

        return None

    def listar(self):
        resultado = []
        actual = self.cabeza

        while actual is not None:
            resultado.append(actual.pedido)
            actual = actual.siguiente

        return resultado

    def actualizar(self, id_pedido, pedido_nuevo):
        actual = self.cabeza

        while actual is not None:
            if actual.pedido["id"] == id_pedido:
                actual.pedido = pedido_nuevo
                return True
            actual = actual.siguiente

        return False

    def eliminar(self, id_pedido):
        actual = self.cabeza
        anterior = None

        while actual is not None:
            if actual.pedido["id"] == id_pedido:
                if anterior is None:
                    self.cabeza = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                return True

            anterior = actual
            actual = actual.siguiente

        return False
