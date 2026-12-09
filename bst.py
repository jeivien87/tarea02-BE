
class NodoProducto:
    def __init__(self, producto):
        self.producto = producto
        self.izquierdo = None
        self.derecho = None


class ArbolProductos:
    def __init__(self):
        self.raiz = None

    def insertar(self, producto):
        nuevo = NodoProducto(producto)

        if self.raiz is None:
            self.raiz = nuevo
        else:
            self.insertar_recursivo(self.raiz, nuevo)

    def insertar_recursivo(self, actual, nuevo):
        id_actual = actual.producto["id"]
        id_nuevo = nuevo.producto["id"]

        if id_nuevo == id_actual:
            raise ValueError("Ya existe un producto con ese ID")

        if id_nuevo < id_actual:
            if actual.izquierdo is None:
                actual.izquierdo = nuevo
            else:
                self.insertar_recursivo(actual.izquierdo, nuevo)
        else:
            if actual.derecho is None:
                actual.derecho = nuevo
            else:
                self.insertar_recursivo(actual.derecho, nuevo)

    def buscar(self, id_producto):
        return self.buscar_recursivo(self.raiz, id_producto)

    def buscar_recursivo(self, actual, id_producto):
        if actual is None:
            return None

        if actual.producto["id"] == id_producto:
            return actual.producto

        if id_producto < actual.producto["id"]:
            return self.buscar_recursivo(actual.izquierdo, id_producto)

        return self.buscar_recursivo(actual.derecho, id_producto)

   
    def in_order(self):
        resultado = []
        self.in_order_recursivo(self.raiz, resultado)
        return resultado

    def in_order_recursivo(self, actual, resultado):
        if actual is not None:
            self.in_order_recursivo(actual.izquierdo, resultado)
            resultado.append(actual.producto)
            self.in_order_recursivo(actual.derecho, resultado)

   
    def pre_order(self):
        resultado = []
        self.pre_order_recursivo(self.raiz, resultado)
        return resultado

    def pre_order_recursivo(self, actual, resultado):
        if actual is not None:
            resultado.append(actual.producto)
            self.pre_order_recursivo(actual.izquierdo, resultado)
            self.pre_order_recursivo(actual.derecho, resultado)

    
    def post_order(self):
        resultado = []
        self.post_order_recursivo(self.raiz, resultado)
        return resultado

    def post_order_recursivo(self, actual, resultado):
        if actual is not None:
            self.post_order_recursivo(actual.izquierdo, resultado)
            self.post_order_recursivo(actual.derecho, resultado)
            resultado.append(actual.producto)
