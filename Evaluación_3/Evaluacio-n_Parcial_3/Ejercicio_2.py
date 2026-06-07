print("¡Bienvenido al sistema de gestión de préstamos de la Biblioteca Central!")

stock_actual = 120
CAPACIDAD_MAXIMA = 120
prestamos_activos = 0

while True:
    print("Menú principal")
    print("1. Libros disponibles")
    print("2. Realizar préstamo")
    print("3. Devolver préstamo")
    print("4. Historial de préstamos")
    print("5. Salir")
    
    opcion = input("Seleccione una opción (1-5): ").strip()
    
    if opcion == "1":
        print(f"\nCantidad actual de libros disponibles: {stock_actual}")
        
    elif opcion == "2":
        if stock_actual == 0:
            print("Lo sentimos, no quedan libros disponibles en este momento.")
        else:
            try:
                cantidad_prestar = int(input(f"¿Cuántos libros desea llevar? (Disponibles {stock_actual}): "))
                
                if cantidad_prestar <= 0:
                    print("¡Error! La cantidad a prestar debe ser mayor a 0.")
                elif cantidad_prestar > stock_actual:
                    print("¡Error! No puede superar el stock disponible de libros.")
                else:
                    stock_actual -= cantidad_prestar
                    prestamos_activos += cantidad_prestar
                    print(f"¡Préstamo exitoso! Ha retirado {cantidad_prestar} libros.")
            except ValueError:
                print("¡Error! Debe ingresar un número entero válido.")
                
    elif opcion == "3":
        if stock_actual >= CAPACIDAD_MAXIMA:
            print("Todos los libros ya están en la biblioteca. No hay libros prestados por devolver.")
        else:
            try:
                libros_prestados_actualmente = CAPACIDAD_MAXIMA - stock_actual
                cantidad_devolver = int(input(f"¿Cuántos libros desea devolver? (Máximo permitido {libros_prestados_actualmente}): "))
                
                if cantidad_devolver <= 0:
                    print("¡Error! La cantidad a devolver debe ser mayor a 0.")
                elif stock_actual + cantidad_devolver > CAPACIDAD_MAXIMA:
                    print(f"¡Error! No puede devolver más libros de la capacidad máxima de la biblioteca ({CAPACIDAD_MAXIMA}).")
                else:
                    stock_actual += cantidad_devolver
                    prestamos_activos -= cantidad_devolver
                    print(f"¡Devolución exitosa! Ha regresado {cantidad_devolver} libros.")
            except ValueError:
                print("¡Error! Debe ingresar un número entero válido.")
                
    elif opcion == "4":
        print(f"\nCantidad total de préstamos activos durante la sesión: {prestamos_activos}")
        
    elif opcion == "5":
        print("\nGracias por utilizar nuestro software, hasta la próxima.")
        break
        
    else:
        print("Opción inválida. Por favor, elija un número del 1 al 5.")