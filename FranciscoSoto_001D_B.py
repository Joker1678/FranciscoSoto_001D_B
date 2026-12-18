#MusicStore

albumes = {
    "A001": ["Thriller", "Michael Jackson", "Pop", 1982, "Epic", False],
    "A002": ["Corazones", "Los Prisioneros", "Rock", 1990, "EMI", True]
}

catalogo = {
    "A001":
    "A002" [12000, 3]
}



def copias_genero(albumes, catalogo, genero):
    total_copias = 0
    for codigo, datos in albumes.items():
        if datos[2].lower() == genero.lower():
            if codigo in catalogo:
                total_copias += catalogo[codigo][1]
    print(f"Total de copias disponibles para el género '{genero}': {total_copias}")

def busqueda_precio(albumes, catalogo, p_minimo, p_maximo):
    encontrados = []
    for codigo, info_precio in catalogo.items():
        precio = info_precio[0]
        copias = info_precio[1]
        if p_minimo <= precio <= p_maximo and copias > 0:
            if codigo in albumes:
                titulo = albumes[codigo][0]
                artista = albumes[codigo][1]
                encontrados.append(f"{artista} - {titulo} (${precio})")
    
    if encontrados:
        encontrados.sort()
        print("Álbumes encontrados:")
        for item in encontrados:
            print(f"- {item}")
    else:
        print("No hay álbumes en ese rango de precios.")

def buscar_codigo(diccionario, codigo):
    return codigo in diccionario

def actualizar_precio(catalogo, codigo, nuevo_precio):
    if buscar_codigo(catalogo, codigo):
        catalogo[codigo][0] = nuevo_precio
        return True
    return False

def agregar_album(albumes, catalogo, codigo, titulo, artista, genero, anio, sello, es_nacional, precio, copias):
    albumes[codigo] = [titulo, artista, genero, anio, sello, es_nacional]
    catalogo[codigo] = [precio, copias]
    print("Álbum agregado exitosamente.")

def eliminar_album(albumes, catalogo, codigo):
    if buscar_codigo(albumes, codigo):
        del albumes[codigo]
        if codigo in catalogo:
            del catalogo[codigo]
        return True
    return False


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción (1-6): "))
            if 1 <= opcion <= 6:
                return opcion
            print("Debe ingresar un número entre 1 y 6.")
        except ValueError:
            print("El valor ingresado tiene que ser un número entero.")

def leer_texto_no_vacio(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("El campo no puede estar vacío ni contener solo espacios.")

def leer_entero_positivo(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            print("Debe ingresar un número entero mayor a 0.")
        except ValueError:
            print("Debe ingresar un número entero válido.")


def main():
    while True:
        print("\n======= MENU PRINCIPAL =======")
        print("1. Copias por género")
        print("2. Búsqueda de álbumes por rango de precio")
        print("3. Actualizar precio de álbum")
        print("4. Agregar álbum")
        print("5. Eliminar álbum")
        print("6. Salir")
        print("==============================")

        opcion = leer_opcion()

        if opcion == 1:
            genero = leer_texto_no_vacio("Ingrese el género a buscar: ")
            copias_genero(albumes, catalogo, genero)

        elif opcion == 2:
            p_max = leer_entero_positivo("Ingrese el precio máximo: ")
            while True:
                p_min = leer_entero_positivo("Ingrese el precio mínimo: ")
                if p_min <= p_max:
                    break
                print("El precio mínimo debe ser menor o igual al precio máximo.")
            busqueda_precio(albumes, catalogo, p_min, p_max)

        elif opcion == 3:
            while True:
                codigo = leer_texto_no_vacio("Ingrese el código del álbum: ")
                nuevo_precio = leer_entero_positivo("Ingrese el nuevo precio: ")
                if actualizar_precio(catalogo, codigo, nuevo_precio):
                    print("Precio actualizado correctamente.")
                else:
                    print("El código no existe.")
                
                repetir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if repetir != 's':
                    break

        elif opcion == 4:
            codigo = leer_texto_no_vacio("Código: ")
            if buscar_codigo(albumes, codigo):
                print("Ese código ya existe en el sistema.")
                continue
            titulo = leer_texto_no_vacio("Título: ")
            artista = leer_texto_no_vacio("Artista: ")
            genero = leer_texto_no_vacio("Género: ")
            anio = leer_entero_positivo("Año de lanzamiento: ")
            sello = leer_texto_no_vacio("Sello discográfico: ")
            
            while True:
                nac = input("¿Es nacional? (s/n): ").strip().lower()
                if nac in ['s', 'n']:
                    es_nacional = (nac == 's')
                    break
                print("Debe ingresar 's' o 'n'.")
                
            precio = leer_entero_positivo("Precio: ")
            copias = leer_entero_positivo("Copias: ")
            agregar_album(albumes, catalogo, codigo, titulo, artista, genero, anio, sello, es_nacional, precio, copias)

        elif opcion == 5:
            codigo = leer_texto_no_vacio("Ingrese el código del álbum a eliminar: ")
            if eliminar_album(albumes, catalogo, codigo):
                print("Álbum eliminado correctamente.")
            else:
                print("El código ingresado no existe.")

        elif opcion == 6:
            print("Programa finalizado.")
            break
