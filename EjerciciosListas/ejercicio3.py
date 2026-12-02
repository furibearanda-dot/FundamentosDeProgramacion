asign = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = []
for subject in asign:
    score = input("¿Qué nota has sacado en " + subject + "? ")
    notas.append(score)
for i in range(len(asign)):
    print("En " + asign[i] + " has sacado " + notas[i])