import random #libreria random

palabras = ["baile", "perro", "gato", "polonia","reina","molly","lucy"]#palabras del juego
palabra = random.choice(palabras)#funcion para elegir la palabra random 

mostrar = "" #variable donde se guarda la palabra
for _ in palabra: #para recorrer cada letra
    mostrar += "_"#agregar guion por cada letra

while "_" in mostrar:# Este ciclo se repetir mientras todavía hayan guiones bajos
    print("La palabra es:", mostrar)  # como va el juego
    letra = input("Ingresa una letra: ")# el usuario tiene que meter una letra

    nueva = ""# Variable donde va la nueva palabra 
    correcta = False# Variable para ver si la letra fue correcta

    for i in range(len(palabra)):# Recorremos cada espacio de la palabra original
        if palabra[i] == letra:# Si la letra dada por el usuario coincide 
            nueva += letra # Agregamos la letra correcta
            correcta = True# Marcamos que si fue correcta
            print("Correcto en la posición", i+1)
        else:
            nueva += mostrar[i]# Si no coincide, mantenemos lo que ya estaba listo

    if not correcta:# Si después de revisar toda la palabra no hubo coincidencias
        print("Incorrecto")

    mostrar = nueva # Actualizamos lo que ve el jugador

print("Ganaste, la palabra era:", palabra)# ganar