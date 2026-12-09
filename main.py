
from fastapi import FastAPI, HTTPException
import json
import os

from bst import ArbolProductos
from linked_list import ListaPedidos

app = FastAPI(title="API de Gestion de Pedidos")


arbol_productos = ArbolProductos()
lista_pedidos = ListaPedidos()


id_producto_siguiente = 1
id_pedido_siguiente = 1


if not os.path.exists("data"):
    os.mkdir("data")

if not os.path.exists("data/productos.json"):
    archivo = open("data/productos.json", "w", encoding="utf-8")
    json.dump([], archivo)
    archivo.close()

if not os.path.exists("data/pedidos.json"):
    archivo = open("data/pedidos.json", "w", encoding="utf-8")
    json.dump([], archivo)
    archivo.close()



def leer_json(ruta):
    archivo = open(ruta, "r", encoding="utf-8")
    datos = json.load(archivo)
    archivo.close()
    return datos



def guardar_json(ruta, datos):
    archivo = open(ruta, "w", encoding="utf-8")
    json.dump(datos, archivo, ensure_ascii=False, indent=4)
    archivo.close()



productos_guardados = leer_json("data/productos.json")

for producto in productos_guardados:
    arbol_productos.insertar(producto)

if productos_guardados:
    id_producto_siguiente = max(producto["id"] for producto in productos_guardados) + 1

pedidos_guardados = leer_json("data/pedidos.json")

for pedido in pedidos_guardados:
    lista_pedidos.agregar(pedido)

if pedidos_guardados:
    id_pedido_siguiente = max(pedido["id"] for pedido in pedidos_guardados) + 1


@app.get("/")
def inicio():
    return {"mensaje": "API de pedidos funcionando", "documentacion": "/docs"}




@app.post("/productos")
def crear_producto(datos: dict):
    global id_producto_siguiente

    if "nombre" not in datos or "precio" not in datos:
        raise HTTPException(status_code=400, detail="Se requiere nombre y precio")

    producto = {
        "id": id_producto_siguiente,
        "nombre": datos["nombre"],
        "precio": datos["precio"]
    }

    arbol_productos.insertar(producto)
    id_producto_siguiente = id_producto_siguiente + 1

    guardar_json("data/productos.json", arbol_productos.in_order())
    return producto


@app.get("/productos")
def listar_productos():
    return arbol_productos.in_order()


@app.get("/productos/recorridos")
def mostrar_recorridos():
    return {
        "in_order": arbol_productos.in_order(),
        "pre_order": arbol_productos.pre_order(),
        "post_order": arbol_productos.post_order()
    }


@app.get("/productos/{id_producto}")
def consultar_producto(id_producto: int):
    producto = arbol_productos.buscar(id_producto)

    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    return producto



@app.post("/pedidos")
def crear_pedido(datos: dict):
    global id_pedido_siguiente

    if "cliente" not in datos or "productos" not in datos:
        raise HTTPException(
            status_code=400,
            detail="Se requiere cliente y productos"
        )

    total = 0


    for item in datos["productos"]:
        producto = arbol_productos.buscar(item["producto_id"])

        if producto is None:
            raise HTTPException(
                status_code=404,
                detail="No existe el producto " + str(item["producto_id"])
            )

        total = total + producto["precio"] * item["cantidad"]

    pedido = {
        "id": id_pedido_siguiente,
        "cliente": datos["cliente"],
        "productos": datos["productos"],
        "total": total
    }

    lista_pedidos.agregar(pedido)
    id_pedido_siguiente = id_pedido_siguiente + 1

    guardar_json("data/pedidos.json", lista_pedidos.listar())
    return pedido


@app.get("/pedidos")
def listar_pedidos():
    return lista_pedidos.listar()


@app.get("/pedidos/{id_pedido}")
def consultar_pedido(id_pedido: int):
    pedido = lista_pedidos.buscar(id_pedido)

    if pedido is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    return pedido


@app.put("/pedidos/{id_pedido}")
def actualizar_pedido(id_pedido: int, datos: dict):
    pedido_anterior = lista_pedidos.buscar(id_pedido)

    if pedido_anterior is None:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    if "cliente" not in datos or "productos" not in datos:
        raise HTTPException(
            status_code=400,
            detail="Se requiere cliente y productos"
        )

    total = 0

    for item in datos["productos"]:
        producto = arbol_productos.buscar(item["producto_id"])

        if producto is None:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        total = total + producto["precio"] * item["cantidad"]

    pedido_nuevo = {
        "id": id_pedido,
        "cliente": datos["cliente"],
        "productos": datos["productos"],
        "total": total
    }

    lista_pedidos.actualizar(id_pedido, pedido_nuevo)
    guardar_json("data/pedidos.json", lista_pedidos.listar())

    return pedido_nuevo


@app.delete("/pedidos/{id_pedido}")
def eliminar_pedido(id_pedido: int):
    resultado = lista_pedidos.eliminar(id_pedido)

    if resultado is False:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    guardar_json("data/pedidos.json", lista_pedidos.listar())
    return {"mensaje": "Pedido eliminado correctamente"}
