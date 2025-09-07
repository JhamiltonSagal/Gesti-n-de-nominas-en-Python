from iCrud import ICrud
from clsJson import JsonFile
from components import Empleado
from company import Valida
from utilities import gotoxy, borrarPantalla, green_color, red_color, yellow_color, reset_color, cyan_color
import time

class CrudEmpleados(ICrud):
    def __init__(self):
        self.json_file = JsonFile('empleados.json')
        self.valida = Valida()
    
    def create(self):
        borrarPantalla()
        gotoxy(10,5)
        print(f"{green_color}=== CREAR EMPLEADO ==={reset_color}")
        
        cedula = self.valida.cedula("Ingrese cédula: ", "Cédula debe tener al menos 8 dígitos", 10, 7)
        
        empleados = self.json_file.read()
        if any(emp['cedula'] == cedula for emp in empleados):
            gotoxy(10,15)
            print(f"{red_color}Error: Ya existe un empleado con esa cédula{reset_color}")
            time.sleep(2)
            return False
        
        nombre = self.valida.solo_letras("Ingrese nombre completo: ", "Solo se permiten letras", 10, 8)
        sueldo = self.valida.solo_decimales("Ingrese sueldo: $", "Ingrese un sueldo válido mayor a 0", 10, 9)
        departamento = self.valida.solo_letras("Ingrese departamento: ", "Solo se permiten letras", 10, 10)
        cargo = self.valida.solo_letras("Ingrese cargo: ", "Solo se permiten letras", 10, 11)
        
        empleado = Empleado(cedula, nombre, sueldo, departamento, cargo)
        
        empleados.append(empleado.getJson())
        self.json_file.save(empleados)
        
        gotoxy(10,13)
        print(f"{green_color}✓ Empleado creado exitosamente{reset_color}")
        time.sleep(2)
        return True
    
    def consult(self):
        borrarPantalla()
        gotoxy(10,5)
        print(f"{cyan_color}=== CONSULTAR EMPLEADOS ==={reset_color}")
        
        empleados = self.json_file.read()
        if not empleados:
            gotoxy(10,7)
            print(f"{yellow_color}No hay empleados registrados{reset_color}")
            time.sleep(2)
            return
        
        fil = 8
        for emp in empleados:
            gotoxy(5,fil)
            print(f"ID:{emp['id']} | Cedúla: {emp['cedula']} | Nombre: {emp['nombre']} | Sueldo: ${emp['sueldo']} | Departamento: {emp['departamento']} | Cargo: {emp['cargo']}")
            fil += 1
        
        gotoxy(10,fil+2)
        input(f"{yellow_color}Presione Enter para continuar...{reset_color}")
    
    def update(self):
        borrarPantalla()
        gotoxy(10,5)
        print(f"{yellow_color}=== MODIFICAR EMPLEADO ==={reset_color}")
        
        cedula = self.valida.cedula("Ingrese cédula del empleado a modificar: ", "Cédula inválida", 10, 7)
        
        empleados = self.json_file.read()
        empleado_encontrado = None
        indice = -1
        
        for i, emp in enumerate(empleados):
            if emp['cedula'] == cedula:
                empleado_encontrado = emp
                indice = i
                break
        
        if not empleado_encontrado:
            gotoxy(10,9)
            print(f"{red_color}Empleado no encontrado{reset_color}")
            time.sleep(2)
            return False
        
        gotoxy(10,9)
        print(f"Datos actuales: {empleado_encontrado['nombre']}")
        
        nombre = self.valida.solo_letras("Nuevo nombre: ", "Solo letras", 10, 11)
        sueldo = self.valida.solo_decimales("Nuevo sueldo: $", "Sueldo inválido", 10, 12)
        departamento = self.valida.solo_letras("Nuevo departamento: ", "Solo letras", 10, 13)
        cargo = self.valida.solo_letras("Nuevo cargo: ", "Solo letras", 10, 14)
        
        empleados[indice].update({
            'nombre': nombre if nombre else empleado_encontrado['nombre'],
            'sueldo': sueldo,
            'departamento': departamento,
            'cargo': cargo
        })
        
        self.json_file.save(empleados)
        gotoxy(10,16)
        print(f"{green_color}✓ Empleado modificado exitosamente{reset_color}")
        time.sleep(2)
        return True
    
    def delete(self):
        borrarPantalla()
        gotoxy(10,5)
        print(f"{red_color}=== ELIMINAR EMPLEADO ==={reset_color}")
        
        cedula = self.valida.cedula("Ingrese cédula del empleado a eliminar: ", "Cédula inválida", 10, 7)
        
        empleados = self.json_file.read()
        empleado_encontrado = None
        
        for i, emp in enumerate(empleados):
            if emp['cedula'] == cedula:
                empleado_encontrado = emp
                empleados.pop(i)
                break
        
        if not empleado_encontrado:
            gotoxy(10,9)
            print(f"{red_color}Empleado no encontrado{reset_color}")
            time.sleep(2)
            return False
        
        self.json_file.save(empleados)
        gotoxy(10,9)
        print(f"{green_color}✓ Empleado eliminado: {empleado_encontrado['nombre']}{reset_color}")
        time.sleep(2)
        return True