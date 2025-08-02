
class Numero:
    def __init__(self, numero):
        self.numero = numero
    
    def EvaluacionNumero(self):
        
        if self.numero & 1:
            print ("El Numero Ingresado Es impar")
            
            if self.numero == 7:
                print ("Se Ha Ingresado Un Comodin")
        else: 
            print ("El Numero Ingresado Es Par")
            
            if self.numero == 10:
                print ("El Numero Ingresado Es 10")
    
    def Suma(self,NumeroParaSumar):
        return self.numero + NumeroParaSumar

if __name__ == "__main__":
    NumeroAEvaluar = Numero(int(input("Ingrese Un Numero: \n")))
    NumeroAEvaluar.EvaluacionNumero()
    TotalGeneral = NumeroAEvaluar.Suma(1)
    print (f"La Suma Total es : {TotalGeneral}")
    print("Nueva Lineas")