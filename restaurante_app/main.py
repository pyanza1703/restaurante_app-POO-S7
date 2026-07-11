import sys
import os


sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def mostrar_menu_opciones():
    
    print("\n--------------------------------------")
    print("        SISTEMA DE RESTAURANTE        ")
    print("--------------------------------------")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("--------------------------------------")
    print("4. Registrar cliente")
    print("5. Listar clientes")
    print("6. Buscar cliente")
    print("--------------------------------------")
    print("7. Salir")

def main():
    sistema = Restaurante()
    
    while True:
        mostrar_menu_opciones()
        opcion = input("\nSeleccione una opción: ").strip()
        
        try:
            if opcion == "1":
                print("\n--- REGISTRAR NUEVO PRODUCTO ---")
                nombre = input("Nombre del producto: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: $"))
                
                nuevo_prod = Producto(nombre, categoria, precio)
                sistema.agregar_producto(nuevo_prod)

            elif opcion == "2":
                sistema.listar_productos()

            elif opcion == "3":
                print("\n--- BUSCAR PRODUCTO ---")
                nombre_buscar = input("Ingrese el nombre del producto a buscar: ")
                sistema.buscar_producto(nombre_buscar)

            elif opcion == "4":
                print("\n--- REGISTRAR NUEVO CLIENTE ---")
                nombre = input("Nombre completo del cliente: ")
                correo = input("Correo electrónico: ")
                id_cliente = input("Identificador único (id_cliente): ")
                
                if not nombre.strip() or not correo.strip() or not id_cliente.strip():
                    print("❌ Error: Todos los campos del cliente son obligatorios.")
                    continue
                    
                nuevo_cliente = Cliente(nombre, correo, id_cliente)
                sistema.agregar_cliente(nuevo_cliente)

            elif opcion == "5":
                sistema.listar_clientes()

            elif opcion == "6":
                print("\n--- BUSCAR CLIENTE ---")
                id_buscar = input("Ingrese el ID del cliente a buscar: ")
                sistema.buscar_cliente(id_buscar)

            elif opcion == "7":
                print("\n👋 ¡Gracias por usar el sistema! Saliendo...")
                break
            else:
                print("❌ Opción inválida. Por favor, seleccione una opción del 1 al 7.")
                
        except ValueError as e:
            
            print(f"\n❌ Error de validación: {e}")
        except Exception as e:
            print(f"\n❌ Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    main()