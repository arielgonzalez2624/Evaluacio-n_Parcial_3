
especialistas_senior = 0
residentes_junior = 0


while True:
    try:
        cantidad_medicos = int(input("¿Cuántos médicos desea registrar?: "))
        if cantidad_medicos > 0:
            break  
        else:
            print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")
    except ValueError:
        print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")

print("iniciando el registro de profesionales")

for i in range(cantidad_medicos):
    print(f"\n-> Registrando al Médico #{i + 1}:")
    
    
    while True:
        nombre_profesional = input("Ingrese Nombre Profesional (mínimo 6 caracteres y sin espacios): ").strip()
        
        
        if len(nombre_profesional) >= 6 and " " not in nombre_profesional:
            break
        else:
            print("¡Nombre inválido! Debe tener al menos 6 caracteres y no incluir espacios.")


    while True:
        try:
            experiencia = int(input("Ingrese los años de experiencia clínica: "))
            if experiencia >= 0: 
                break
            else:
                print("¡Error clínico! Ingresa un número entero positivo para la experiencia.")
        except ValueError:
            print("¡Error clínico! Ingresa un número entero positivo para la experiencia.")


    if experiencia > 5:
        especialistas_senior += 1
        print(f"Resultado: {nombre_profesional} clasificado como Especialista Senior.")
    else:
        residentes_junior += 1
        print(f"Resultado: {nombre_profesional} clasificado como Residente Junior.")


print(f"¡El hospital cuenta con {especialistas_senior} Especialistas Senior y {residentes_junior} Residentes Junior! ¡Sistema listo para operar!")
