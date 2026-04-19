# Juan Esteban Arcila Espitia
# Programa para gestionar un consultorio odontologico
# Programacion II
# Universidad de Manizales
# Profesor: Jose Ubaldo Carvajal

class Cliente:
    cedula: str
    nombre: str
    telefono: str
    tipo_cliente: str
    tipo_atencion: str
    cantidad: int
    prioridad: str
    fecha_cita: str
    valor_total: float

lista_clientes: list[Cliente] = []

def calcular_valor(tipo_cliente, tipo_atencion, cantidad):
    if tipo_cliente == "Particular":
        cita = 80000
        if tipo_atencion == "Limpieza":
            atencion = 60000
        elif tipo_atencion == "Calzas":
            atencion = 80000
        elif tipo_atencion == "Extraccion":
            atencion = 100000
        else:
            atencion = 50000

    elif tipo_cliente == "EPS":
        cita = 5000
        if tipo_atencion == "Limpieza":
            atencion = 0
        elif tipo_atencion == "Calzas":
            atencion = 40000
        elif tipo_atencion == "Extraccion":
            atencion = 40000
        else:
            atencion = 0

    else:
        cita = 30000
        if tipo_atencion == "Limpieza":
            atencion = 0
        elif tipo_atencion == "Calzas":
            atencion = 10000
        elif tipo_atencion == "Extraccion":
            atencion = 10000
        else:
            atencion = 0

    return cita + (atencion * cantidad)

def agregar_cliente():
    cedula = input("Cedula: ")
    nombre = input("Nombre: ")
    telefono = input("Telefono: ")

    print("Tipo de cliente:  1.Particular  2.EPS  3.Prepagada")
    op_tc = input("Opcion: ")
    if op_tc == "1":
        tipo_cliente = "Particular"
    elif op_tc == "2":
        tipo_cliente = "EPS"
    else:
        tipo_cliente = "Prepagada"

    print("Tipo de atencion:  1.Limpieza  2.Calzas  3.Extraccion  4.Diagnostico")
    op_ta = input("Opcion: ")
    if op_ta == "1":
        tipo_atencion = "Limpieza"
    elif op_ta == "2":
        tipo_atencion = "Calzas"
    elif op_ta == "3":
        tipo_atencion = "Extraccion"
    else:
        tipo_atencion = "Diagnostico"

    if tipo_atencion == "Limpieza" or tipo_atencion == "Diagnostico":
        cantidad = 1
    else:
        cantidad = int(input("Cantidad: "))

    print("Prioridad:  1.Normal  2.Urgente")
    op_pr = input("Opcion: ")
    if op_pr == "1":
        prioridad = "Normal"
    else:
        prioridad = "Urgente"

    fecha_cita = input("Fecha de la cita (DD/MM/AAAA): ")

    valor_total = calcular_valor(tipo_cliente, tipo_atencion, cantidad)

    cliente = Cliente()
    cliente.cedula = cedula
    cliente.nombre = nombre
    cliente.telefono = telefono
    cliente.tipo_cliente = tipo_cliente
    cliente.tipo_atencion = tipo_atencion
    cliente.cantidad = cantidad
    cliente.prioridad = prioridad
    cliente.fecha_cita = fecha_cita
    cliente.valor_total = valor_total

    lista_clientes.append(cliente)
    print(f"Cliente registrado. Valor a pagar: ${valor_total}")

def ver_estadisticas():
    if len(lista_clientes) == 0:
        print("No hay clientes registrados")
        return

    total_clientes = len(lista_clientes)
    ingresos_totales = 0
    clientes_extraccion = 0

    for cliente in lista_clientes:
        ingresos_totales = ingresos_totales + cliente.valor_total
        if cliente.tipo_atencion == "Extraccion":
            clientes_extraccion = clientes_extraccion + 1

    print(f"Total clientes: {total_clientes}")
    print(f"Ingresos totales: ${ingresos_totales}")
    print(f"Clientes para extraccion: {clientes_extraccion}")

def ver_lista_ordenada():
    if len(lista_clientes) == 0:
        print("No hay clientes registrados")
        return

    n = len(lista_clientes)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if lista_clientes[j].valor_total < lista_clientes[j + 1].valor_total:
                aux = lista_clientes[j]
                lista_clientes[j] = lista_clientes[j + 1]
                lista_clientes[j + 1] = aux

    for cliente in lista_clientes:
        print(f"{cliente.cedula} | {cliente.nombre} | {cliente.tipo_atencion} | ${cliente.valor_total}")

def buscar_cliente():
    if len(lista_clientes) == 0:
        print("No hay clientes registrados")
        return

    cedula_buscar = input("Ingrese la cedula a buscar: ")
    cliente_encontrado = None

    for cliente in lista_clientes:
        if cliente.cedula == cedula_buscar:
            cliente_encontrado = cliente

    if cliente_encontrado == None:
        print("Cliente no encontrado")
    else:
        print(f"Cliente: {cliente_encontrado.nombre} | Atencion: {cliente_encontrado.tipo_atencion} | Valor: ${cliente_encontrado.valor_total}")

def main():
    continuar = True
    while continuar == True:
        print("...... Consultorio Odontologico ......")
        print("1. Registrar cliente")
        print("2. Ver estadisticas")
        print("3. Ver lista ordenada por valor")
        print("4. Buscar cliente por cedula")
        print("5. Salir")
        opcion = input("Ingrese la opcion: ")

        if opcion == "1":
            agregar_cliente()
        if opcion == "2":
            ver_estadisticas()
        if opcion == "3":
            ver_lista_ordenada()
        if opcion == "4":
            buscar_cliente()
        if opcion == "5":
            continuar = False

if __name__ == "__main__":
    main()