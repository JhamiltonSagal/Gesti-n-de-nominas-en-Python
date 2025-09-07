from clsJson import JsonFile
from components import Empleado, Nomina, DetalleNomina
from company import Valida
from utilities import gotoxy, borrarPantalla, green_color, red_color, yellow_color, reset_color, cyan_color, blue_color
from functools import reduce
import time

class CrudNominas:
    def __init__(self):
        self.json_empleados = JsonFile('empleados.json')
        self.valida = Valida()
    
    def generar_nomina(self):
        borrarPantalla()
        gotoxy(10,5)
        print(f"{green_color}=== GENERAR NÓMINA ==={reset_color}")
        
        aniomes = ""
        while True:
            gotoxy(10,7)
            print(" "*50)
            gotoxy(10,7)
            aniomes = input(f"{cyan_color}Ingrese año-mes (YYYYMM): {reset_color}")
            if len(aniomes) == 6 and aniomes.isdigit():
                break
            gotoxy(10,8)
            print(f"{red_color}Formato inválido. Use YYYYMM{reset_color}")
            time.sleep(1)
            gotoxy(10,8)
            print(" "*50)
        
        empleados_data = self.json_empleados.read()
        if not empleados_data:
            gotoxy(10,9)
            print(f"{red_color}No hay empleados para generar nómina{reset_color}")
            time.sleep(2)
            return
        
        nomina = Nomina(aniomes)
        
        gotoxy(10,9)
        print(f"{yellow_color}Procesando empleados...{reset_color}")
        
        for i, emp_data in enumerate(empleados_data, 1):
            empleado = Empleado(emp_data['cedula'], emp_data['nombre'], emp_data['sueldo'], 
                              emp_data['departamento'], emp_data['cargo'])
            
            detalle = DetalleNomina(i, empleado, emp_data['sueldo'], Nomina.BONO, Nomina.PRESTAMO)
            nomina.agregar_detalle(detalle)
        
        json_nomina = JsonFile(f'nomina_{aniomes}.json')
        json_nomina.save(nomina.getJson())
        
        gotoxy(10,11)
        print(f"{green_color}✓ Nómina generada exitosamente para {aniomes}{reset_color}")
        gotoxy(10,12)
        print(f"{cyan_color}Total empleados: {len(nomina.detalles)}{reset_color}")
        gotoxy(10,13)
        print(f"{cyan_color}Total neto: ${nomina.neto:.2f}{reset_color}")
        
        time.sleep(3)
    
    def consultar_nomina(self):
        borrarPantalla()
        gotoxy(10,5)
        print(f"{cyan_color}=== CONSULTAR NÓMINA ==={reset_color}")
        
        aniomes = ""
        while True:
            gotoxy(10,7)
            print(" "*50)
            gotoxy(10,7)
            aniomes = input(f"{yellow_color}Ingrese año-mes (YYYYMM): {reset_color}")
            if len(aniomes) == 6 and aniomes.isdigit():
                break
            gotoxy(10,8)
            print(f"{red_color}Formato inválido{reset_color}")
            time.sleep(1)
            gotoxy(10,8)
            print(" "*50)
        
        json_nomina = JsonFile(f'nomina_{aniomes}.json')
        nomina_data = json_nomina.read()
        
        if not nomina_data:
            gotoxy(10,9)
            print(f"{red_color}No existe nómina para {aniomes}{reset_color}")
            time.sleep(2)
            return
        
        gotoxy(5,10)
        print(f"{blue_color}=== NÓMINA {aniomes} ==={reset_color}")
        gotoxy(5,11)
        print(f"Total Ingresos: ${nomina_data['tot_ing']:.2f}")
        gotoxy(5,12)
        print(f"Total Descuentos: ${nomina_data['tot_des']:.2f}")
        gotoxy(5,13)
        print(f"Total Neto: ${nomina_data['neto']:.2f}")
        
        fil = 15
        gotoxy(5,fil)
        print(f"{cyan_color}{'EMPLEADO':<20} {'SUELDO':<10} {'BONO':<8} {'IESS':<8} {'PRESTAMO':<10} {'NETO':<10}{reset_color}")
        fil += 1
        
        for detalle in nomina_data['detalles']:
            gotoxy(5,fil)
            print(f"{detalle['empleado']:<20} ${detalle['sueldo']:<9.2f} ${detalle['bono']:<7.2f} ${detalle['iess']:<7.2f} ${detalle['prestamo']:<9.2f} ${detalle['neto']:<9.2f}")
            fil += 1
        
        gotoxy(10,fil+2)
        input(f"{yellow_color}Presione Enter para continuar...{reset_color}")
    
    def estadisticas_nomina(self):
        borrarPantalla()
        gotoxy(10,5)
        print(f"{blue_color}=== ESTADÍSTICAS DE NÓMINA ==={reset_color}")
        
        aniomes = ""
        while True:
            gotoxy(10,7)
            print(" "*50)
            gotoxy(10,7)
            aniomes = input(f"{yellow_color}Ingrese año-mes (YYYYMM): {reset_color}")
            if len(aniomes) == 6 and aniomes.isdigit():
                break
            gotoxy(10,8)
            print(f"{red_color}Formato inválido{reset_color}")
            time.sleep(1)
            gotoxy(10,8)
            print(" "*50)
        
        json_nomina = JsonFile(f'nomina_{aniomes}.json')
        nomina_data = json_nomina.read()
        
        if not nomina_data:
            gotoxy(10,9)
            print(f"{red_color}No existe nómina para {aniomes}{reset_color}")
            time.sleep(2)
            return
        
        detalles = nomina_data['detalles']
        
        total_empleados = len(detalles)
        
        netos = [d['neto'] for d in detalles]
        total_neto = reduce(lambda a, b: a + b, netos)
        
        sueldos = list(map(lambda d: d['sueldo'], detalles))
        promedio_sueldos = reduce(lambda a, b: a + b, sueldos) / len(sueldos)
        
        empleados_sueldo_alto = list(filter(lambda d: d['sueldo'] > 1000, detalles))
        
        empleado_mayor_neto = max(detalles, key=lambda d: d['neto'])
        empleado_menor_neto = min(detalles, key=lambda d: d['neto'])
        
        fil = 9
        gotoxy(5,fil)
        print(f"{green_color}ESTADÍSTICAS GENERALES:{reset_color}")
        fil += 1
        gotoxy(5,fil)
        print(f"• Total empleados: {total_empleados}")
        fil += 1
        gotoxy(5,fil)
        print(f"• Total neto pagado: ${total_neto:.2f}")
        fil += 1
        gotoxy(5,fil)
        print(f"• Promedio sueldos: ${promedio_sueldos:.2f}")
        fil += 1
        gotoxy(5,fil)
        print(f"• Empleados sueldo > $1000: {len(empleados_sueldo_alto)}")
        fil += 2
        
        gotoxy(5,fil)
        print(f"{cyan_color}EXTREMOS:{reset_color}")
        fil += 1
        gotoxy(5,fil)
        print(f"• Mayor neto: {empleado_mayor_neto['empleado']} (${empleado_mayor_neto['neto']:.2f})")
        fil += 1
        gotoxy(5,fil)
        print(f"• Menor neto: {empleado_menor_neto['empleado']} (${empleado_menor_neto['neto']:.2f})")
        
        fil += 2
        gotoxy(5,fil)
        print(f"{yellow_color}ANÁLISIS ADICIONAL:{reset_color}")
        fil += 1
        
        departamentos = {d['empleado']: 'N/A' for d in detalles} 
        gotoxy(5,fil)
        print(f"• Empleados únicos: {len(set(d['empleado'] for d in detalles))}")
        
        gotoxy(10,fil+3)
        input(f"{yellow_color}Presione Enter para continuar...{reset_color}")
