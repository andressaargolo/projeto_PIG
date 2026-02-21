linha= 6
coluna= 10

matriz= [[" " for j in range(coluna)] for i in range(linha)]

for i in range(linha):
    matriz [i] [0] = "#"
    matriz [i] [coluna-1]="#"


for j in range(coluna):
    matriz [0][j] ="#"
    matriz [linha -1][j]="#"

matriz[1][2] = "J"
indestrutivel = matriz[1][3] = "v"
indestrutivel = matriz[2][3] = "v"
indestrutivel = matriz[3][3] = "v"
indestrutivel = matriz[3][6] = "v"
indestrutivel = matriz[4][6] = "v"
indestrutivel = matriz[3][2] = "v"
indestrutivel = matriz[1][6] = "v"
destrutível = matriz[1][6] = "D"
destrutível = matriz[3][8] = "D"
destrutível = matriz[3][1] = "D"
destrutível = matriz[3][5] = "D"
inimigo = matriz[3][4] = "I"
inimigo = matriz[1][8] = "I"
for caracter in matriz:
    print(" ".join(caracter))

