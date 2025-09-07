from company import Menu
from crudEmpleados import CrudEmpleados
from crudNominas import CrudNominas
from utilities import borrarPantalla, gotoxy, green_color, red_color, blue_color, reset_color

def main():
    crud_empleados = CrudEmpleados()
    crud_nominas = CrudNominas()
    
    while True:
        borrarPantalla()
        gotoxy(15,3)
        print(f"{blue_color}╔══════════════════════════════════╗{reset_color}")
        gotoxy(15,4)
        print(f"{blue_color}║      SISTEMA DE NÓMINAS          ║{reset_color}")
        gotoxy(15,5)
        print(f"{blue_color}╚══════════════════════════════════╝{reset_color}")
        
        opciones_principales = [
            "1. Gestión de Empleados",
            "2. Gestión de Nóminas",
            "3. Salir"
        ]
        
        menu_principal = Menu("=== MENÚ PRINCIPAL ===", opciones_principales, 20, 7)
        opcion = menu_principal.menu()
        
        if opcion == "1":
            menu_empleados(crud_empleados)
        elif opcion == "2":
            menu_nominas(crud_nominas)
        elif opcion == "3":
            gotoxy(20,15)
            print(f"{green_color}¡Gracias por usar el sistema!{reset_color}")
            break
        else:
            gotoxy(20,15)
            print(f"{red_color}Opción inválida{reset_color}")
            time.sleep(1)

def menu_empleados(crud):
    while True:
        borrarPantalla()
        opciones_empleados = [
            "1. Crear Empleado",
            "2. Consultar Empleados", 
            "3. Modificar Empleado",
            "4. Eliminar Empleado",
            "5. Volver al menú principal"
        ]
        
        menu_emp = Menu("=== GESTIÓN DE EMPLEADOS ===", opciones_empleados, 20, 5)
        opcion = menu_emp.menu()
        
        if opcion == "1":
            crud.create()
        elif opcion == "2":
            crud.consult()
        elif opcion == "3":
            crud.update()
        elif opcion == "4":
            crud.delete()
        elif opcion == "5":
            break

def menu_nominas(crud):
    while True:
        borrarPantalla()
        opciones_nominas = [
            "1. Generar Nómina",
            "2. Consultar Nómina",
            "3. Estadísticas de Nómina", 
            "4. Volver al menú principal"
        ]
        
        menu_nom = Menu("=== GESTIÓN DE NÓMINAS ===", opciones_nominas, 20, 5)
        opcion = menu_nom.menu()
        
        if opcion == "1":
            crud.generar_nomina()
        elif opcion == "2":
            crud.consultar_nomina()
        elif opcion == "3":
            crud.estadisticas_nomina()
        elif opcion == "4":
            break

if __name__ == "__main__":
    import time
    main()