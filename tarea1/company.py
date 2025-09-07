from utilities import borrarPantalla, gotoxy, red_color, green_color, yellow_color, reset_color
import time

class Menu:
    def __init__(self, titulo="", opciones=[], col=6, fil=1):
        self.titulo = titulo
        self.opciones = opciones
        self.col = col
        self.fil = fil
        
    def menu(self):
        col_original = self.col
        fil_original = self.fil
        
        gotoxy(self.col, self.fil)
        print(self.titulo)
        
        col_opciones = self.col - 5
        fil_actual = self.fil
        
        for opcion in self.opciones:
            fil_actual += 1
            gotoxy(col_opciones, fil_actual)
            print(opcion)
        
        gotoxy(self.col, fil_actual + 2)
        opc = input(f"{yellow_color}Elija opcion[1...{len(self.opciones)}]: {reset_color}")
        
        self.col = col_original
        self.fil = fil_original
        
        return opc

class Valida:
    def solo_numeros(self,mensaje,mensajeError,col,fil):
        while True: 
            gotoxy(col,fil)
            print(" "*50)
            gotoxy(col,fil)            
            valor = input(f"{green_color}{mensaje}{reset_color}")
            try:
                if float(valor) >= 0:
                    break
            except:
                gotoxy(col,fil+1)
                print(f"{red_color}{mensajeError}{reset_color}")
                time.sleep(1)
                gotoxy(col,fil+1)
                print(" "*50)
        return float(valor)

    def solo_letras(self,mensaje,mensajeError,col,fil): 
        while True:
            gotoxy(col,fil)
            print(" "*50)
            gotoxy(col,fil)
            valor = str(input(f"{green_color}{mensaje}{reset_color}"))
            if valor.replace(" ","").isalpha() and len(valor.strip()) > 0:
                break
            else:
                gotoxy(col,fil+1)
                print(f"{red_color}{mensajeError}{reset_color}")
                time.sleep(1)
                gotoxy(col,fil+1)
                print(" "*50)
        return valor.strip()

    def solo_decimales(self,mensaje,mensajeError,col,fil):
        while True:
            gotoxy(col,fil)
            print(" "*50)
            gotoxy(col,fil)
            valor = str(input(f"{green_color}{mensaje}{reset_color}"))
            try:
                valor = float(valor)
                if valor > 0:
                    break
            except:
                gotoxy(col,fil+1)
                print(f"{red_color}{mensajeError}{reset_color}")
                time.sleep(1)
                gotoxy(col,fil+1)
                print(" "*50)
        return valor
    
    def cedula(self,mensaje,mensajeError,col,fil):
        while True:
            gotoxy(col,fil)
            print(" "*50)
            gotoxy(col,fil)
            valor = str(input(f"{green_color}{mensaje}{reset_color}"))
            if len(valor) >= 8 and valor.isdigit():
                break
            else:
                gotoxy(col,fil+1)
                print(f"{red_color}{mensajeError}{reset_color}")
                time.sleep(1)
                gotoxy(col,fil+1)
                print(" "*50)
        return valor