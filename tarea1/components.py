class Empleado:
    next = 1
    
    def __init__(self, cedula="", nombre="", sueldo=0.0, departamento="", cargo=""):
        Empleado.next += 1
        self.__id = Empleado.next
        self.cedula = cedula
        self.nombre = nombre
        self.sueldo = sueldo
        self.departamento = departamento
        self.cargo = cargo
    
    def show(self):
        print(f"ID:{self.__id} Cédula:{self.cedula} Nombre:{self.nombre} Sueldo:${self.sueldo} Depto:{self.departamento} Cargo:{self.cargo}")
    
    def getJson(self):
        return {
            "id": self.__id,
            "cedula": self.cedula,
            "nombre": self.nombre,
            "sueldo": self.sueldo,
            "departamento": self.departamento,
            "cargo": self.cargo
        }

class DetalleNomina:
    def __init__(self, id, empleado, sueldo, bono, prestamo):
        self.id = id
        self.empleado = empleado
        self.sueldo = sueldo
        self.bono = bono
        self.tot_ing = sueldo + bono
        self.iess = round(sueldo * 0.0945, 2)
        self.prestamo = prestamo
        self.tot_des = self.iess + prestamo
        self.neto = self.tot_ing - self.tot_des
    
    def getJson(self):
        return {
            "id": self.id,
            "empleado": self.empleado.nombre,
            "cedula": self.empleado.cedula,
            "sueldo": self.sueldo,
            "bono": self.bono,
            "tot_ing": self.tot_ing,
            "iess": self.iess,
            "prestamo": self.prestamo,
            "tot_des": self.tot_des,
            "neto": self.neto
        }

class Nomina:
    next = 1
    BONO = 50.0
    PRESTAMO = 20.0
    
    def __init__(self, aniomes=""):
        Nomina.next += 1
        self.__id = Nomina.next
        self.aniomes = aniomes
        self.tot_ing = 0.0
        self.tot_des = 0.0
        self.neto = 0.0
        self.detalles = []
    
    def agregar_detalle(self, detalle):
        self.detalles.append(detalle)
        self.calcular_totales()
    
    def calcular_totales(self):
        self.tot_ing = sum(d.tot_ing for d in self.detalles)
        self.tot_des = sum(d.tot_des for d in self.detalles)
        self.neto = self.tot_ing - self.tot_des
    
    def getJson(self):
        return {
            "id": self.__id,
            "aniomes": self.aniomes,
            "tot_ing": self.tot_ing,
            "tot_des": self.tot_des,
            "neto": self.neto,
            "detalles": [d.getJson() for d in self.detalles]
        }