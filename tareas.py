notas = []

def crear_nota():
    tarea = input("Escribe la tarea: ")
    fecha_inicio = input("Fecha inicio: ")
    fecha_final = input("Fecha final: ")
    
    estado = "pendiente"

    nota = {
        "tarea": tarea,
        "inicio": fecha_inicio,
        "final": fecha_final,
        "estado": estado
    }

    notas.append(nota)

    archivo = open("historial.txt", "a")
    archivo.write(tarea + "," + fecha_inicio + "," + fecha_final + "," + estado + "\n")
    archivo.close()

    print("Nota guardada")


def ver_notas():
    if notas == []:
        print("No hay notas")
    else:
        for i in range(len(notas)):
            print(i + 1, "-", notas[i])


def ver_historial():
    try:
        archivo = open("historial.txt", "r")
        contenido = archivo.read()
        print("\nHistorial de tareas:")
        print(contenido)
        archivo.close()
    except:
        print("No hay historial todavía")