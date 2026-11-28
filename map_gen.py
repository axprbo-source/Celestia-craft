# map_gen.py — genera land.txt con dos montanas, valle y pinchos

W, H = 20, 42   # ancho x alto del mapa

g = [[1]*W for _ in range(H)]

def p(y, x, h):
    if 0 <= y < H and 0 <= x < W:
        g[y][x] = h

# ================================================================
# MONTANA 1  (norte, y=0-9)  — camino con pinchos, bandera roja
# ================================================================

# Cuerpo solido
for y in range(10):
    for x in range(W):
        g[y][x] = 8

# Entrada desde el valle
for x in range(8, 12):
    p(9, x, 2)

# Corredor 1 — Oeste  (y=8-9, x=2-9, h=3)
for x in range(2, 10):
    p(8, x, 3);  p(9, x, 3)

# Corredor 2 — Norte  (x=2-3, y=5-8, h sube 3→5)
for y in range(5, 9):
    h = min(3 + (8 - y), 5)
    p(y, 2, h);  p(y, 3, h)

# Corredor 3 — Este   (y=4-5, x=2-16, h=5)
for x in range(2, 17):
    p(4, x, 5);  p(5, x, 5)

# Corredor 4 — Norte  (x=14-15, y=1-4, h sube 5→7)
for y in range(1, 5):
    h = min(5 + (4 - y), 7)
    p(y, 14, h);  p(y, 15, h)

# Corredor 5 — Oeste  (y=0-1, x=8-15, h=7)
for x in range(8, 16):
    p(0, x, 7);  p(1, x, 7)

# Cima montana 1  (bandera roja en game.py)
p(0, 9, 8);  p(0, 10, 8)

# ================================================================
# VALLE  (y=10-19)  — plano, jugador aparece aqui
# ================================================================
for y in range(10, 20):
    for x in range(W):
        g[y][x] = 1

# ================================================================
# MONTANA 2  (sur, y=20-41)  — mas grande, camino y pinchos
# Pico h=14 en (10,32); bandera azul en game.py
# ================================================================
CX2, CY2, PEAK2 = 10, 32, 14

# 1. Exterior piramidal — da la forma natural de montana desde fuera
for y in range(20, H):
    for x in range(W):
        dist = max(abs(x - CX2), abs(y - CY2))
        g[y][x] = max(1, PEAK2 - dist)

# 2. Cuerpo solido interior — convierte el nucleo en paredes de h=14
#    Solo donde la piramide ya tenia h>=6 (preserva las laderas bajas)
for y in range(24, H):
    for x in range(W):
        dist = max(abs(x - CX2), abs(y - CY2))
        if max(1, PEAK2 - dist) >= 6:
            g[y][x] = 14

# 3. Tallar el camino (restaura alturas caminables en los corredores)

# Corredor A — Este: y=24-25, x=9-16, h=6
#   Dos carriles para el pincho que viene despues
for x in range(9, 17):
    p(24, x, 6);  p(25, x, 6)

# Corredor B — Sur: x=15-16, y=25-29, h sube 6→10
#   Sube un bloque por fila mientras avanza hacia la cima
for y in range(25, 30):
    h = 6 + (y - 25)        # y=25→6  y=26→7  y=27→8  y=28→9  y=29→10
    p(y, 15, h);  p(y, 16, h)

# Corredor C — Oeste: y=29 h=10, y=30 h=11, x=6-16
#   Dos carriles; el pincho bloquea uno en x=11
for x in range(6, 17):
    p(29, x, 10);  p(30, x, 11)

# Corredor D — Sur: x=6-7, y=30-32, h sube 11→13
for y in range(30, 33):
    h = 11 + (y - 30)       # y=30→11  y=31→12  y=32→13
    p(y, 6, h);  p(y, 7, h)

# Viraje final al Este + cima
p(32, 7, 13);  p(32, 8, 13)
p(32, 9, 14);  p(32, 10, 14)   # CIMA montana 2

# ================================================================
with open('land.txt', 'w') as f:
    for y in range(H):
        f.write(' '.join(str(g[y][x]) for x in range(W)) + '\n')

print(f"Mapa {W}x{H} generado en land.txt")
print(f"  Montana 1 : y= 0- 9   pico h= 8  en (9-10,  0)")
print(f"  Valle     : y=10-19   jugador en  (10, 13, 2)")
print(f"  Montana 2 : y=20-41   pico h=14  en (9-10, 32)")
