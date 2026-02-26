from datetime import date

class calculadora:
    def __init__(self, usuario, numeros, tipo_operacion):
        self.__usuario = usuario
        self.__numeros = numeros
        self.__tipo_operacion = tipo_operacion 
        self.__resultado = None
        self.__fecha_uso = date.today()
        
    def calcular(self):
        n1 = self.__numeros.get_numero1()
        n2 = self.__numeros.get_numero2()
        
        if self.__tipo_operacion == "suma":
            self.__resultado = n1 + n2
        elif self.__tipo_operacion == "resta":
            self.__resultado = n1 - n2
        elif self.__tipo_operacion == "multiplicacion":
            self.__resultado = n1 * n2 
        elif self.__tipo_operacion == "division":
            if n2 != 0:
                self.__resultado = n1 / n2
            else:
                self.__resultado = "error: division por cero"
        else:
            self.__resultado = "operacion no valida"
    
    def mostrar_registro(self):
        self.__usuario.mostrar_info()
        self.__numeros.mostrar_info()
        print("tipo de operacion:", self.__tipo_operacion)
        print("resultado:", self.__resultado)
        print("fecha de uso:", self.__fecha_uso)
        print("-" * 40)