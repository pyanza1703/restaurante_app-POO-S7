from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        
        self._lista_productos = []
        self._lista_clientes = []

    
    def agregar_producto(self, producto: Producto):
        self._lista_productos.append(producto)
        print(f"✅ Producto '{producto.nombre}' registrado con éxito.")

    def listar_productos(self):
        if not self._lista_productos:
            print("⚠️ No hay productos registrados en el sistema.")
            return
        print("\n--- LISTA DE PRODUCTOS ---")
        for prod in self._lista_productos:
            print(prod.mostrar_informacion())

    def buscar_producto(self, nombre_buscar: str):
        encontrados = [p for p in self._lista_productos if nombre_buscar.lower() in p.nombre.lower()]
        if not encontrados:
            print(f"❌ No se encontró ningún producto que coincida con '{nombre_buscar}'.")
            return
        print(f"\n🔍 Resultados para productos '{nombre_buscar}':")
        for prod in encontrados:
            print(prod.mostrar_informacion())

    
    def agregar_cliente(self, cliente: Cliente):
        self._lista_clientes.append(cliente)
        print(f"✅ Cliente '{cliente.nombre}' registrado con éxito.")

    def listar_clientes(self):
        if not self._lista_clientes:
            print("⚠️ No hay clientes registrados en el sistema.")
            return
        print("\n--- LISTA DE CLIENTES ---")
        for cli in self._lista_clientes:
            print(cli.mostrar_informacion())

    def buscar_cliente(self, id_buscar: str):
        encontrados = [c for c in self._lista_clientes if id_buscar.lower() in c.id_cliente.lower()]
        if not encontrados:
            print(f"❌ No se encontró ningún cliente con el ID '{id_buscar}'.")
            return
        print(f"\n🔍 Resultados para clientes '{id_buscar}':")
        for cli in encontrados:
            print(cli.mostrar_informacion())