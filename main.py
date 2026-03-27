from fastapi import FastAPI, Body

app=FastAPI()

productos = [
    {   
        "codigo": 1,
        "nombre": "esfero",
        "valor": 32000,
        "existencias": 10 
    },
    {
        "codigo": 2,
        "nombre": "cuaderno",
        "valor": 31000,
        "existencias": 19
    }
]


@app.get("/productos")
def get_productos():
    return productos

@app.get("/producto/{codigo}")
def get_productos(codigo:int):
    if codigo <= 0:
        return {"mensaje": "El codigo debe ser mayor a cero"}

    for producto in productos:
        if producto["codigo"] == codigo:
            return producto
    return {"mensaje": "producto no encontrado"}

@app.post("/productos")
def crear_producto(nombre: str, valor: float, existencias: int):

    if valor <= 0 or existencias <= 0:
        return {"mensaje": "Valor y existencias deben ser mayores a cero"}

    nuevo_codigo = len(productos) + 1

    nuevo={
        "codigo": nuevo_codigo,
        "nombre": nombre,
        "valor": valor,
        "existencias": existencias,
    }

    productos.append(nuevo)
    return productos

@app.put("/producto/{codigo}")
def updateProducto(codigo:int,
    nombre: str=Body(),
    valor: float=Body(),
    existencias: int=Body()):
    if valor <= 0 or existencias <= 0:
        return {"mensaje": "Valor y existencias deben ser mayores a cero"}

    for producto in productos:
        if producto["codigo"]==codigo:

            antes = producto.copy()

            producto["nombre"]=nombre
            producto["valor"]=valor
            producto["existencias"]=existencias
            
            return {
                "antes": antes,
                "despues": producto
            }

        return {"mensaje": "Producto no encontrado"}


@app.delete("/productos/{codigo}")
def deleteProducto(codigo:int):
    for producto in productos:
        if producto["codigo"]==codigo:
            eliminado = producto.copy()
            productos.remove(producto)
            return  {
                "mensaje": "Producto eliminado",
                "producto": eliminado
            }

        return {"mensaje": "Producto no encontrado"}
    

@app.get('/')
def mensaje():
    return "Bienvenidos a FastAPI ingenieros de sistemas"

@app.get("/{nombre}")
def mensaje(nombre:str):
    return f"Bienvenidos {nombre}"
