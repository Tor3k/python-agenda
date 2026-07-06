opcion = 0
def menu():
    while True:
        try:
            opcion = int(input('''
                ---------- AGENDA ----------
                
                1. Ver contacto
                2. Agregar contacto
                3. Buscar contacto
                4. Eliminar contacto
                5. Salir
                
                '''))
            
            return opcion
        except ValueError:
            print("Debe ingresar un numero valido")

contactos = []
def ver_cont():
    for contacto in contactos:
        print(contacto)
def agregar_cont():
    nombre = input('Agregar nombre nuevo contacto: ')
    numero = input('Agregar numero de nuevo contacto: ')
    contacto = [nombre, numero]
    contactos.append(contacto)
    print('Contacto: ',nombre,' agregado')
def buscar_cont():
    nombre = input('nombre de contacto que desea buscar: ')
    for contacto in contactos:
        if nombre == (contacto[0]):
            print(contacto)
def eliminar_cont():
    nombre = input('nombre de contacto que desea eliminar: ')
    for contacto in contactos:
        if nombre == (contacto[0]):
            contactos.remove(contacto)
      
while opcion != 5:
    opcion = menu()
    if 1<= opcion <=5:
        if opcion == 1:
            ver_cont()
        elif opcion == 2:
            agregar_cont()
        elif opcion == 3:
            buscar_cont()
        elif opcion == 4:
            eliminar_cont()
    else:
        print('Debe ingresar un numero entre el 1 y el 5')
