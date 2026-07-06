import funciones
    
def menuPrincipal():
    print("\t\t....:::: M E N U  P R I N C I P A L ::::...\n")
    opcion=input("\n\t1.- Agregar\n\t2.- Borrar\n\t3.- Modificar\n\t4.- Mostrar\n\t5.- Buscar\n\t6.- Limpiar\n\t7.- Salir\n\t\tEscribe una opción: ").strip()
    return opcion
     
def agregarPeliculas(pelis):
    print("\t\t....:::: AGREGAR CARACTERISTICAS A UNA PELICULA ::::...\n")
    caracteristica=input("Ingresa la caracteristica: ").upper().strip()
    valor=input("Ingresa el valor  la caracteristica: ").upper().strip()
    pelis[caracteristica]=valor
    funciones.accionExitosa()
    
def mostrarPeliculas(pelis):
    print("\t\t....:::: MOSTRAR LAS CARACTERISTICAS DE LA PELICULA ::::...\n")
    if len(pelis)>0:
        print("\tCaracteristica\t\tValor")
        for i in pelis:
            print(f"\t{i}\t\t{pelis[i]}")
        funciones.espereTecla()
    else:
        input("... !No existe ninguna caracteristica en la Pelicula, verifique!")
   
def limpiarPeliculas(pelis):
     print("\t\t....:::: BORRRAS TODAS LAS CARACTERISTICAS DE PELICULA ::::...\n") 
     if len(pelis)>0:
         opc=""
         while opc!="si" and opc!="no":
             opc=input("¿Deseas borrar TODAS las caracteristicas de la pelicula (Si/No)? ").lower().strip()
         if opc=="si":
             pelis.clear()
             funciones.accionExitosa()
     else:
         input("\n\t...¡No existen caracteristicas que borrar, verifique! ....")
    
def buscarPeliculas(pelis):
    print("\t\t....:::: BUSCAR CARACTERISTICAS DE LA PELICULA ::::...\n")   
    caracteristica=input("Escribe el nombre de la caracteristica: ").upper().strip()
    print("\Caracteristica\t\Valor")
    noencontro=False
    for i in pelis:
        if caracteristica==i:
            print(f"\t{i}\t\t{pelis[i]}")
            noencontro=True
        funciones.espereTecla()
    if not(noencontro):
        input("\n\t...¡No existe la caracteristica que andas buscando!...")
        
def borrarPeliculas(pelis):
    posiciones=[]
    print("\t\t....:::: BORRAR PELICULAS ::::...\n")   
    peli=input("Escribe el nombre de la pelicula: ").upper().strip()
    if peli in pelis:
        for i in range(0,len(pelis)):
            if peli==pelis[i]:
              opc=input("¿Deseas borrar la pelicula (Si/No)? ").lower().strip()
              while opc!="si" and opc!="no":
                opc=input("¿Deseas borrar la pelicula (Si/No)? ").lower().strip()
              if opc=="si":
                posiciones.append(i)
        if len(posiciones)>0:
            for i in range(0,len(posiciones)):
                pelis.remove(peli)
        funciones.accionExitosa()
    else:
        input("\n\t...¡No existe la pelicula que andas buscando!...")

def modificarPeliculas(pelis):
    print("\t\t....:::: MODIFICAR PELICULAS ::::...\n")   
    caracteristica=input("Escribe el nombre de la caracteristica: ").upper().strip()
    noencontro=True
    for i in pelis:
        if caracteristica==i:
          opc=""
          while opc!="si" and opc!="no":
            opc=input("¿Deseas mofificar la caracteristica (Si/No)? ").lower().strip()
    if opc=="si":
            pelis[i]=input("Escribe el nuevo nombre: ").upper().strip()
            funciones.accionExitosa()
            noencontro=False
    if noencontro:
            input("\n\t...¡No existe la caracteristica que andas buscando!...")

def buscarPeliculas2(pelis):
    print("\t\t....:::: BUSCAR CARACTERISTICAS DE LA PELICULA ::::...\n")   
    caracteristica = input("Escribe el nombre de la caracteristica: ").upper().strip()
    print("\tCaracteristica\t\tValor")
    encontrado = False

    for i in pelis:
        if caracteristica == i.upper().strip():
            print(f"\t{i}\t\t{pelis[i]}")
            encontrado=True
            break
    if not encontrado:
        input("\n\t...¡No existe la caracteristica que andas buscando!...")
    else:
        funciones.espereTecla()