from models import Estudiante, SessionLocal, crear_tablas   

def crear_estudiante(session):
    print("=== CREAR ESTUDIANTE ===")
    n = input("Ingresa el nombre del estudiante: ")
    c = input("Ingresa la carrera del estudiante: ")

    if not n or not c:
        print("Nombre y carrera no pueden estar vacios.")
        return  
    
    nuevo_estudiante = Estudiante(nombre=n, carrera=c)
    session.add(nuevo_estudiante)
    session.commit()
    session.refresh(nuevo_estudiante)
    print(f"Estudiante creado con ID: {nuevo_estudiante.id}")   

def listar_estudiantes(session):
    print("=== LISTA DE ESTUDIANTES ===")
    estudiantes = session.query(Estudiante).all()
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return
    for e in estudiantes:
        print(f"ID: {e.id}, Nombre: {e.nombre}, Carrera: {e.carrera}")

def actualizar_estudiante(session):
    print("=== ACTUALIZAR ESTUDIANTE ===")
    try:
        estudiante_id = int(input("Ingresa el ID del estudiante a actualizar: "))
    except ValueError:
        print("ID invalido. Debe ser un numero entero.")
        return
    
    estudiante = session.query(Estudiante).get(estudiante_id)
    if not estudiante:
        return
    
    print(f"Estudiante a actualizar: {estudiante_id} | Nombre: {estudiante.nombre}, Carrera: {estudiante.carrera}")
    nombre_nuevo = input("Ingresa el nuevo nombre (dejar vacio para no cambiar): ")
    carrera_nueva = input("Ingresa la nueva carrera (dejar vacio para no cambiar): ")
    if nombre_nuevo:
        estudiante.nombre = nombre_nuevo
    if carrera_nueva:
        estudiante.carrera = carrera_nueva
    session.commit()
    print("Estudiante actualizado correctamente.")



def eliminar_estudiante(session):
    pass
    

def menu():
    print(
        """
        ==============================
        ==============================
        1) Crear estudiante
        2) Listar estudiante
        3) Actualizar estudiante
        4) Eliminar estudiante
        5) Salir
        """
        
    )


def main():
    #CREA LAS TABLAS SI AUN NO EXISTEN
    crear_tablas()
    # sesion de trabajo
    session = SessionLocal()
    try:
        while True:
            menu()
            opcion = input("Seleccione una opcion: ")
            if opcion == "1":
                crear_estudiante(session)
            elif opcion == "2":
                listar_estudiantes(session)
            elif opcion == "3":
                actualizar_estudiante(session)
            elif opcion == "4":
                eliminar_estudiante(session)
            elif opcion == "0":
                break
            else:
                print("Opcion no valida. Intente de nuevo.")
    finally:
        session.close() 

    
if __name__ == "__main__":
    main()