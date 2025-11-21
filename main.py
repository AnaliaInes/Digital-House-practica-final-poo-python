# Funciones para la interfaz de consola:

from clases.cliente import Cliente
from clases.inventario import Inventario
from clases.producto import Producto
from clases.venta import Venta
from clases.mascota import Perro, Gato

def registrar_mascota():
    tipo = input("Ingrese el tipo de la mascota (perro / gato): ").strip().lower()
    nombre = input("Ingrese el nombre de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))
    salud = input("Ingrese el estado de salud de la mascota: ")
    precio = float(input("Ingrese el precio de la mascota: "))
   
    if tipo == 'perro':
        raza = input("Ingrese la raza del perro: ")
        nivel_de_energia = input("Ingrese el nivel de energía del perro: ")
        mascota = Perro(nombre, edad, salud, precio, raza, nivel_de_energia)
    elif tipo == 'gato':
        raza = input("Ingrese la raza del gato: ")
        independencia = input("Ingrese el nivel de independencia del gato: ")
        mascota = Gato(nombre, edad, salud, precio, raza, independencia)
    else:
        print("Tipo de mascota no reconocido.")
        return
    
    return mascota

def registrar_cliente():
    nombre = input("Ingrese el nombre del cliente: ")
    telefono = input("Ingrese el teléfono del cliente: ")
    email = input("Ingrese el email del cliente: ")    
    cliente = Cliente(nombre, telefono, email)    
    return cliente

def registrar_producto():
    nombre = input("Ingrese el nombre del producto: ")
    categoria = input("Ingrese la categoría del producto: ")
    cantidad = int(input("Ingrese la cantidad del producto: "))
    precio = float(input("Ingrese el precio del producto: "))
    producto = Producto(nombre,categoria, cantidad, precio)
    return producto


def registrar_venta(clientes, inventario):
    nombre_cliente = input("Ingrese el nombre del cliente: ")
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None)
    if not cliente:
        print("Cliente no encontrado.")
        return
    
    productos = []
    while True:
        nombre_producto = input("Ingrese el nombre del producto a comprar (o 'salir' para terminar): ")
        if not nombre_producto:
            break
        producto = next((p for p in inventario.lista_de_productos if p.nombre == nombre_producto), None)
        if producto:
            productos.append(producto)
        else:
            print("Producto no encontrada en el inventario.")

    if productos:
        venta = Venta(cliente, productos)
        venta.registrar_venta()
        print("Venta registrada exitosamente.")
    else:
        print("No se agregaron productos a la venta.") 

def mostrar_menu():
    print("=== Menú de la Veterinaria ===")
    print("1. Registrar mascota")
    print("2. Registrar cliente")
    print("3. Registrar producto")
    print("4. Registrar venta")
    print("5. Mostrar informacion acerca de mascotas")
    print("6. Mostrar informacion acerca de clientes")
    print("7. Mostrar informacion acerca de productos")
    print("8. Generar alerta de inventario")
    print("9. Salir")

def main():
    mascotas = []
    clientes = []
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            mascota = registrar_mascota()
            if mascota:
                mascotas.append(mascota)
                print("Mascota registrada exitosamente.")

        elif opcion == '2':
            cliente = registrar_cliente()
            if cliente:
                clientes.append(cliente)
                print("Cliente registrado exitosamente.")
                            
        elif opcion == '3':
            producto = registrar_producto()
            if producto:
                inventario.agregar_producto(producto)
                print("Producto registrado exitosamente.")

        elif opcion == '4':
            registrar_venta(clientes, inventario)

        elif opcion == '5':
            for m in mascotas:
                print(m.mostrar_info())
                if isinstance(m, Perro) or isinstance(m, Gato):
                    print(m.mostrar_caracteristicas())

        elif opcion == '6':
            for c in clientes:
                print(c.mostrar_info())

        elif opcion == '7':
            for p in inventario.lista_de_productos:
                print(p.mostrar_info())

        elif opcion == '8':
            umbral = int(input("Ingrese el umbral mínimo de inventario: "))
            print(inventario.generar_alerta(umbral))


        elif opcion == '9':
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    main()