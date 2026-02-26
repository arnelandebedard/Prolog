import subprocess
import pyttsx3

def consultar_prolog(sintomas):
    lista = "[" + ",".join(sintomas) + "]"
    query = f"diagnostico(E, {lista}), tratamiento(E, T), write(E), write('|'), write(T), nl, fail ; true."
    
    result = subprocess.run(
        ["swipl", "-g", query, "-t", "halt", "experto.pl"],
        capture_output=True, text=True
    )
    return result.stdout.strip()

def hablar(texto):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(texto)
    engine.runAndWait()

def main():
    print("=== Sistema Experto de Diagnóstico ===")
    print("Síntomas disponibles:")
    print("fiebre, tos, congestion_nasal, dolor_cuerpo,")
    print("perdida_olfato, dificultad_respirar,")
    print("estornudos, ojos_llorosos,")
    print("dolor_estomago, nauseas, acidez")
    print()
    
    entrada = input("Ingresa tus síntomas separados por coma: ")
    sintomas = [s.strip() for s in entrada.split(",")]
    
    resultado = consultar_prolog(sintomas)
    
    if not resultado:
        mensaje = "No encontré diagnóstico con esos síntomas."
    else:
        lineas = resultado.split("\n")
        mensaje = ""
        for linea in lineas:
            if "|" in linea:
                enfermedad, tratamiento = linea.split("|")
                mensaje += f"Diagnóstico: {enfermedad}. Tratamiento: {tratamiento}. "
    
    print("\n" + mensaje)
    hablar(mensaje)

main()