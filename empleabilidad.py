print("====================================")
print("       JUEGO DE EMPLEABILIDAD")
print("====================================")
print("Responde a las preguntas con A, B o C.")
print("Cada respuesta correcta suma 1 punto.")

puntos = 0

# PREGUNTA 1
print("\n1. ¿Qué es un contrato de trabajo?")
print("A. Un acuerdo entre trabajador y empresa")
print("B. Un documento del banco")
print("C. Un título académico")

respuesta = input("Tu respuesta: ")

if respuesta.upper() == "A":
    print("¡Correcto!")
    puntos = puntos + 1
else:
    print("Incorrecto. La respuesta correcta era A.")

# PREGUNTA 2
print("\n2. ¿Qué organismo gestiona la Seguridad Social?")
print("A. La Policía")
print("B. La Tesorería General de la Seguridad Social")
print("C. El Ayuntamiento")

respuesta = input("Tu respuesta: ")

if respuesta.upper() == "B":
    print("¡Correcto!")
    puntos = puntos + 1
else:
    print("Incorrecto. La respuesta correcta era B.")

# PREGUNTA 3
print("\n3. ¿Qué es el salario?")
print("A. El dinero que paga el trabajador")
print("B. El dinero que recibe el trabajador por su trabajo")
print("C. Una ayuda del Ayuntamiento")

respuesta = input("Tu respuesta: ")

if respuesta.upper() == "B":
    print("¡Correcto!")
    puntos = puntos + 1
else:
    print("Incorrecto. La respuesta correcta era B.")

# PREGUNTA 4
print("\n4. ¿Qué es el finiquito?")
print("A. El documento que recoge las cantidades pendientes al finalizar el contrato")
print("B. Un contrato nuevo")
print("C. Una multa")

respuesta = input("Tu respuesta: ")

if respuesta.upper() == "A":
    print("¡Correcto!")
    puntos = puntos + 1
else:
    print("Incorrecto. La respuesta correcta era A.")

# PREGUNTA 5
print("\n5. ¿Qué ley regula principalmente las relaciones laborales?")
print("A. La Ley de Tráfico")
print("B. El Estatuto de los Trabajadores")
print("C. La Constitución Europea")

respuesta = input("Tu respuesta: ")

if respuesta.upper() == "B":
    print("¡Correcto!")
    puntos = puntos + 1
else:
    print("Incorrecto. La respuesta correcta era B.")

# PREGUNTA 6
print("\n6. ¿Qué es una nómina?")
print("A. Un documento que recoge el salario y sus deducciones")
print("B. Un documento de vacaciones")
print("C. Una solicitud de empleo")

respuesta = input("Tu respuesta: ")

if respuesta.upper() == "A":
    print("¡Correcto!")
    puntos = puntos + 1
else:
    print("Incorrecto. La respuesta correcta era A.")

# PREGUNTA 7
print("\n7. ¿Qué significa PRL?")
print("A. Programa de Recursos Laborales")
print("B. Prevención de Riesgos Laborales")
print("C. Permiso de Responsabilidad Laboral")

respuesta = input("Tu respuesta: ")

if respuesta.upper() == "B":
    print("¡Correcto!")
    puntos = puntos + 1
else:
    print("Incorrecto. La respuesta correcta era B.")

# PREGUNTA 8
print("\n8. ¿Qué derecho tiene un trabajador?")
print("A. Recibir un salario por su trabajo")
print("B. No cumplir ningún horario")
print("C. No respetar las normas de seguridad")

respuesta = input("Tu respuesta: ")

if respuesta.upper() == "A":
    print("¡Correcto!")
    puntos = puntos + 1
else:
    print("Incorrecto. La respuesta correcta era A.")

# PREGUNTA 9
print("\n9. ¿Qué es el desempleo?")
print("A. Tener dos trabajos")
print("B. Estar de vacaciones")
print("C. Estar sin trabajo y buscar empleo")

respuesta = input("Tu respuesta: ")

if respuesta.upper() == "C":
    print("¡Correcto!")
    puntos = puntos + 1
else:
    print("Incorrecto. La respuesta correcta era C.")

# PREGUNTA 10
print("\n10. ¿Qué documento acredita que una persona ha trabajado en una empresa?")
print("A. El certificado de empresa")
print("B. El DNI")
print("C. El carné de conducir")

respuesta = input("Tu respuesta: ")

if respuesta.upper() == "A":
    print("¡Correcto!")
    puntos = puntos + 1
else:
    print("Incorrecto. La respuesta correcta era A.")

# RESULTADO FINAL
print("\n====================================")
print("          RESULTADO FINAL")
print("====================================")

print("Has acertado", puntos, "de 10 preguntas")

porcentaje = (puntos / 10) * 100

print("Porcentaje de aciertos:", porcentaje, "%")

if porcentaje >= 90:
    print("¡Excelente! Dominas la empleabilidad.")
elif porcentaje >= 75:
    print("¡Muy bien! Sabes bastante.")
elif porcentaje >= 60:
    print("¡Bien! Pero puedes mejorar.")
else:
    print("¡Toca estudiar un poco más!")

print("====================================")
print("        GRACIAS POR JUGAR")
print("====================================")