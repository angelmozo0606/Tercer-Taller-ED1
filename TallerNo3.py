
import csv
import os

class F:

    def sequential_search_file(self, filename, value, param):
        index_param = -1
        with open(filename, "r", encoding="utf-8") as file:
            for i, line in enumerate(file):
                arr = line.strip().split(",")
                if i == 0:
                    try:
                        index_param = arr.index(param)
                    except Exception:
                        return f"No encontré la columna {param}"
                elif arr[index_param] == value:
                    return arr
        return -1

    def read(self, filename):
        with open(filename, "r", encoding="utf-8") as f:
            for linea in f:
                print(linea.strip())

    def write(self, filename, dictionary):
        enable = 1
        id = 1
        with open(filename, "w", encoding="utf-8") as f:
            labels = list(dictionary[0].keys())
            f.write("id,")
            for label in labels:
                f.write(label + ",")
            f.write("status" + "\n")
            for a in dictionary:
                count = 0
                f.write(str(id)+ ",")
                for d in a.values():
                    f.write(str(d))
                    count += 1
                    f.write(",")
                id += 1
                f.write(str(enable)+"\n")

    def delete(self, filename, id):
        lines = []
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
        new_list = []
        for l in lines:
            arr = l.strip().split(',')
            if str(arr[0]) == str(id):
                arr[-1] = "0"
                l = ",".join(arr) + "\n"
            new_list.append(l)
        self.write_array(filename, new_list)

    def write_array(self, filename, lines):
        with open(filename, "w", encoding="utf-8") as f:
            for l in lines:
                f.write(l)


f = F()

CLIENTES_FILE = "clientes.csv"
PEDIDOS_FILE = "pedidos.csv"


if not os.path.exists(CLIENTES_FILE):
    clientes = [
        {"id_cliente": "1", "nombre": "Juan", "apellido": "Perez", "telefono": "3123456789", "activo": "1"},
        {"id_cliente": "2", "nombre": "María", "apellido": "Gómez", "telefono": "3112233445", "activo": "1"},
        {"id_cliente": "3", "nombre": "Carlos", "apellido": "Ramírez", "telefono": "3205566778", "activo": "0"}
    ]
    f.write(CLIENTES_FILE, clientes)

if not os.path.exists(PEDIDOS_FILE):
    pedidos = [
        {"id_pedido": "1", "id_cliente": "1", "producto": "Laptop", "precio": "2500.00", "cantidad": "1", "activo": "1"},
        {"id_pedido": "2", "id_cliente": "2", "producto": "Mouse", "precio": "20.50", "cantidad": "2", "activo": "1"},
        {"id_pedido": "3", "id_cliente": "1", "producto": "Teclado", "precio": "45.00", "cantidad": "1", "activo": "1"},
        {"id_pedido": "4", "id_cliente": "3", "producto": "Monitor", "precio": "150.00", "cantidad": "1", "activo": "0"}
    ]
    f.write(PEDIDOS_FILE, pedidos)




def registrar_cliente():
    nombre = input("Ingrese el nombre: ")
    apellido = input("Ingrese el apellido: ")
    telefono = input("Ingrese el teléfono: ")

    with open(CLIENTES_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()

    ultimo_id = int(lines[-1].split(",")[0]) if len(lines) > 1 else 0
    nuevo_id = ultimo_id + 1

    with open(CLIENTES_FILE, "a", encoding="utf-8") as file:
        file.write(f"{nuevo_id},{nombre},{apellido},{telefono},1\n")

    print(f"Cliente registrado con ID {nuevo_id}")


def listar_clientes():
    print("\n--- LISTA DE CLIENTES ---")
    f.read(CLIENTES_FILE)


def eliminar_cliente():
    listar_clientes()
    cliente_id = input("Ingrese el ID del cliente a eliminar: ")
    f.delete(CLIENTES_FILE, cliente_id)
    print("Cliente eliminado.")


def registrar_pedido():
    listar_clientes()
    cliente_id = input("Ingrese el ID del cliente: ")

    resultado = f.sequential_search_file(CLIENTES_FILE, cliente_id, "id")
    if resultado == -1 or resultado[-1] == "0":
        print("❌ Cliente no encontrado o inactivo.")
        return

    producto = input("Ingrese el producto: ")
    precio = input("Ingrese el precio: ")
    cantidad = input("Ingrese la cantidad: ")

    
    with open(PEDIDOS_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()
    ultimo_id = int(lines[-1].split(",")[0]) if len(lines) > 1 else 0
    nuevo_id = ultimo_id + 1

    with open(PEDIDOS_FILE, "a", encoding="utf-8") as file:
        file.write(f"{nuevo_id},{cliente_id},{producto},{precio},{cantidad},1\n")

    print(f"Pedido registrado con ID {nuevo_id}")


def listar_pedidos_cliente():
    cliente_id = input("Ingrese el ID del cliente: ")
    print(f"\n--- PEDIDOS DEL CLIENTE {cliente_id} ---")
    with open(PEDIDOS_FILE, "r", encoding="utf-8") as file:
        for i, linea in enumerate(file):
            if i == 0:
                continue
            datos = linea.strip().split(",")
            if datos[1] == cliente_id and datos[-1] == "1":
                print(f"{datos[0]} - {datos[2]} | Precio: {datos[3]} | Cantidad: {datos[4]}")


def guardar_venta():
    listar_clientes()
    cliente_id = input("Ingrese el ID del cliente: ")

    resultado = f.sequential_search_file(CLIENTES_FILE, cliente_id, "id")
    if resultado == -1 or resultado[-1] == "0":
        print("Cliente no encontrado o inactivo.")
        return

    continuar = "s"
    while continuar.lower() == "s":
        registrar_pedido()
        continuar = input("¿Desea agregar otro producto? (s/n): ")


def listar_ventas_cliente():
    nombre_cliente = input("Ingrese el nombre del cliente: ")
    total = 0

    with open(CLIENTES_FILE, "r", encoding="utf-8") as file:
        next(file)
        cliente_id = None
        for linea in file:
            datos = linea.strip().split(",")
            if datos[1].lower() == nombre_cliente.lower() and datos[-1] == "1":
                cliente_id = datos[0]
                apellido = datos[2]
                break

    if not cliente_id:
        print(" Cliente no encontrado o inactivo.")
        return

    print(f"--- VENTAS DE {nombre_cliente} {apellido} ---")
    with open(PEDIDOS_FILE, "r", encoding="utf-8") as file:
        next(file)
        for linea in file:
            datos = linea.strip().split(",")
            if datos[1] == cliente_id and datos[-1] == "1":
                subtotal = float(datos[3]) * int(datos[4])
                total += subtotal
                print(f"{datos[2]} | Cantidad: {datos[4]} | Precio unit: {datos[3]} | Subtotal: {subtotal}")
    print(f"TOTAL: {total}")



while True:
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Registrar un cliente")
    print("2. Listar clientes")
    print("3. Eliminar un cliente")
    print("4. Registrar un pedido")
    print("5. Listar pedidos de un cliente")
    print("6. Guardar una venta")
    print("7. Listar ventas realizadas por cliente")
    print("8. Salir")
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        registrar_cliente()
    elif opcion == "2":
        listar_clientes()
    elif opcion == "3":
        eliminar_cliente()
    elif opcion == "4":
        registrar_pedido()
    elif opcion == "5":
        listar_pedidos_cliente()
    elif opcion == "6":
        guardar_venta()
    elif opcion == "7":
        listar_ventas_cliente()
    elif opcion == "8":
        print("Gracias, vuelva pronto")
        break
    else:
        print("Opción no válida.")
