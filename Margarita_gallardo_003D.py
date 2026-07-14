
planes = {
'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}

inscripciones = {
'F001': [14990, 30],
'F002': [22990, 10],
'F003': [39990, 0],
'F004': [35990, 6],
'F005': [159990, 2],
'F006': [18990, 15],
}

def validar_no_vacio(dato):
    return str(dato).strip() != ""

def validar_entero_mayor_igual_cero(dato):
    try:
        valor = int(dato)
        return True
    except ValueError:
        return False
    
def validar_entero_mayor_cero(dato):
    try:
        valor = int(dato)
        return valor > 0
    except ValueError:
        return False
    
def validar_respuesta(dato):
    if dato.lower == "s":
        return True
    else:
        return False
    
def validar_tipo(dato):
    if dato.lower().strip() == dato:
        return dato


#opcion 1
def cupos_tipo():
    tipo= input('Ingrese tipo de plan que necesita evaluar : ').lower().strip()
    if tipo in planes:
        informacion=planes[tipo]
        for codigo, tipo in planes.items():
            if tipo == tipo:
                codigo_encontrado = codigo
                
        print(f' ----Información Plan:{tipo}----')
        print (f'Clave: {codigo_encontrado}')
        if codigo_encontrado in inscripciones:
            datos = inscripciones(codigo_encontrado)
            print(f'Cupos disponibles: {datos[1]}')
        else:
            print('Clave no existe en inscripciones')
    else:
        print('Error, tipo de plan no existe')



#opcion 4
def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
    cod_lower = codigo.lower()
    for cod in planes.keys():
        if cod.lower() == cod_lower:
            return False
        planes[codigo] = [nombre, tipo, duracion, acceso_piscina, incluye_clases, horario]   
        inscripciones[codigo] = [precio, cupos]
        return True
    
def eliminar_plan():
    codigo_eliminar=input('Ingrese codigo de plan que desea eliminar : ')
    codigo_eliminar = codigo.upper().strip()
    for cod in planes.keys():
        if codigo.lower == codigo_eliminar:
            del planes[cod]
            del inscripciones[cod]
            return True
    return False    





while True:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")

    while True:
        try:
            opcion = int(input('Ingrese la opcion necesaria (1, 2, 3, 4, 5, 6) : '))
            if 1 <= opcion <= 6:
                break
            else:
                print("Debe seleccionar una opción válida")
        except:
            print("Debe seleccionar una opción válida")


    if opcion == 1:
        cupos_tipo()
    

    if opcion == 4:

        print('\n-----Ingresar nuevo plan-----')
        codigo = input(' Ingrese codigo del nuevo plan : ')
        nombre = input(' Ingrese nombre del nuevo plan : ')
        tipo = input(' Ingrese tipo del nuevo plan : ')
        duracion = input(' Ingrese duración del nuevo plan : ')
        acceso_piscina = input(' ¿ Nuevo plan tiene acceso a piscina (s/n) : ')
        incluye_clases = input(' ¿ Nuevo plan incluye clases (s/n) : ')
        horario = input(' Ingrese horario del nuevo plan : ')
        precio = input(' Ingrese precio del nuevo plan : ')
        cupos = input(' Ingrese cupos disponibles del nuevo plan : ')

        val_codigo = validar_no_vacio(codigo) 
        val_nombre = validar_no_vacio(nombre) 
        val_tipo = validar_tipo(tipo)
        val_duracion = validar_entero_mayor_cero(duracion)
        val_acceso = validar_respuesta(acceso_piscina)
        val_incluye = validar_respuesta(incluye_clases)
        val_horario = validar_no_vacio(horario) 
        val_precio = validar_entero_mayor_cero(precio)
        val_cupos = validar_entero_mayor_igual_cero(cupos)

        if not val_codigo:
            print ('Error, el codigo esta vacio')
        if not val_nombre:
            print ('Error, el nombre esta vacio')
        if not val_tipo:
            print ('Error, el tipo no corresponde')
        if not val_duracion:
            print ('Error, el valor duración esta vacio')
        if not val_acceso:
            print ('El plan no tiene acceso a piscina')
        if not val_incluye:
            print ('El plan no incluye clases')
        if not val_horario:
            print ('Error, el valor horario esta vacio')
        if not val_precio:
            print ('Error, el precio debe ser entero mayor a 0')
        if not val_cupos:
            print ('Error, el valor cupo debe ser entero mayor o igual a 0 ')

        agregado = agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos)
        if agregado:
            print (' Plan agregado exitosamente')
        else:
            print ('El codigo ya existe')

    
    elif opcion == 5:
        eliminar_plan()


    elif opcion == 6:
        print("Programa finalizado.")
        break











