import random
def simularLanzamientoMoneda(numeroDeLanzamientos):
    #inicializar el contadores de cara y sello
   caras = 0
   sellos = 0

   for i in range(numeroDeLanzamientos):
       numeroAleatorio = random.random()
    
       if numeroAleatorio < 0.5:
           caras += 1
       else:
           sellos += 1

   porcemtajeCaras = (caras / numeroDeLanzamientos) * 100
   porcemtajeSellos = (sellos / numeroDeLanzamientos) * 100
  


   print("Resultados:")

   print(f"Total de sello: {sellos} ({porcemtajeSellos:.2f})%")

   print(f"Total de cara: {caras} ({porcemtajeCaras:.2f})%")
       
if __name__ == "__main__":
    lanzamiento = int(input("¿Cuántas veces quieres lanzar la moneda? "))
    simularLanzamientoMoneda(lanzamiento)
    