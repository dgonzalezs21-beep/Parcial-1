import re

PALABRAS_CLAVE = {"INSERT", "SHOW", "estudiante", "curso"}

PATRON_ESTUDIANTE = r"^202[0-9]-[0-9]{5}$"
PATRON_CURSO = r"^[A-Z]{3}[0-9]{3}$"


def analizar_comando(instruccion):
    instruccion = instruccion.strip()

    if not instruccion.endswith(";"):
        return "Error: falta punto y coma (;)"
    
    partes = instruccion[:-1].split()

    if len(partes) < 3:
        return "Error: instruccion incompleta"

    accion = partes[0]

    if accion == "INSERT" and partes[1] == "estudiante":
        if len(partes) != 4:
            return "Error: formato invalido en INSERT estudiante"
        
        nombre_est, cod_est = partes[2], partes[3]

        if not nombre_est.isalpha():
            return f"Error: nombre invalido ({nombre_est})"
        if not re.match(PATRON_ESTUDIANTE, cod_est):
            return f"Error: codigo de estudiante invalido ({cod_est})"

        return "Instruccion valida: ejecutada"

    elif accion == "INSERT" and partes[1] == "curso":
        if len(partes) != 4:
            return "Error: formato invalido en INSERT curso"
        
        nombre_cur, cod_cur = partes[2], partes[3]

        if not nombre_cur.isalpha():
            return f"Error: nombre de curso invalido ({nombre_cur})"
        if not re.match(PATRON_CURSO, cod_cur):
            return f"Error: codigo de curso invalido ({cod_cur})"

        return "Instruccion valida: ejecutada"

    elif accion == "SHOW" and partes[1] == "estudiante":
        if len(partes) != 3:
            return "Error: formato invalido en SHOW estudiante"
        
        nombre_est = partes[2]
        if not nombre_est.isalpha():
            return f"Error: nombre invalido ({nombre_est})"
        
        return "Instruccion valida: ejecutada"

    elif accion == "SHOW" and partes[1] == "curso":
        if len(partes) != 3:
            return "Error: formato invalido en SHOW curso"
        
        cod_cur = partes[2]
        if not re.match(PATRON_CURSO, cod_cur):
            return f"Error: codigo de curso invalido ({cod_cur})"
        
        return "Instruccion valida: ejecutada"

    else:
        return "Error: instruccion no reconocida"


def ejecutar_archivo(ruta_archivo):
    with open(ruta_archivo, "r") as f:
        contenido = f.readlines()

    for instruccion in contenido:
        resultado = analizar_comando(instruccion)
        print(resultado)


if __name__ == "__main__":
    ejecutar_archivo("programa.txt")
