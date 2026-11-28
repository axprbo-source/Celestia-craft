<div align="center">

# 🏔️ Celestia-Craft

**Juego 3D de escalada y construcción con bloques, inspirado en Minecraft y Celeste. Hecho con Python y Panda3D.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Panda3D](https://img.shields.io/badge/Panda3D-engine-red)
![Estado](https://img.shields.io/badge/estado-en%20desarrollo-orange)

<!-- ![Captura del juego](docs/screenshot.png) -->

</div>

---

## 📖 Descripción

**Celestia-Craft** es un videojuego 3D de mundo de bloques en el que tu personaje debe escalar una montaña esquivando pinchos, mientras puedes construir y destruir bloques a tu alrededor. Combina la estética de bloques de Minecraft con el reto de plataformas y escalada de Celeste.

El mundo se genera a partir de un archivo de texto (`land.txt`) que describe la altura de cada columna de bloques, y el color de cada bloque cambia con la altura: tierra, pasto, piedra, roca y nieve en la cima.

## 🎯 Objetivo del juego

1. Empiezas en el **valle** que separa las dos montañas.
2. Sube por los corredores de la **Montaña 1** (la del norte, con la bandera roja).
3. Evita los **pinchos naranjas**: si los tocas, reapareces en el punto de inicio.
4. Llega a la **cima** para ganar y ver el mensaje *"¡Llegaste a la cima!"*.

La **Montaña 2** (al sur, con la bandera azul) es más grande y también tiene camino y pinchos para explorar.

## ✨ Características

- 🧱 Colocar y destruir bloques en tiempo real
- 🏔️ Mapa con dos montañas y un valle, generado con un script (`map_gen.py`)
- 🌈 Colores de bloques según la altura (tierra → pasto → piedra → nieve)
- ☠️ Pinchos que te reaparecen en el inicio al tocarlos
- 🚩 Banderas en las cimas (roja y azul)
- 🎥 Tres cámaras: primera persona, tercera persona y cámara libre
- 🕹️ Tres modos de juego: construcción (vuelo), normal y espectador
- ⏳ Pantalla de carga con logo y animación de "Cargando..."

## 🛠️ Tecnologías

- **Python 3.10+**
- **[Panda3D](https://www.panda3d.org/)** (motor 3D)

## 📦 Instalación

1. Clona el repositorio:

   ```bash
   git clone https://github.com/TU-USUARIO/Celestia-craft.git
   cd Celestia-craft
   ```

2. (Opcional) Crea un entorno virtual:

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # Linux / macOS
   ```

3. Instala Panda3D:

   ```bash
   pip install panda3d
   ```

## ▶️ Cómo ejecutar

1. **Genera el mapa** (crea el archivo `land.txt`):

   ```bash
   python map_gen.py
   ```

2. **Inicia el juego:**

   ```bash
   python game.py
   ```

> Asegúrate de que en la misma carpeta estén el modelo `block`, la textura `block.png` y la imagen del logo, porque el juego los carga al iniciar.

## 🎮 Controles

| Acción                        | Tecla |
|-------------------------------|-------|
| Avanzar                       | `W`   |
| Retroceder                    | `S`   |
| Moverse a la izquierda        | `D`   |
| Moverse a la derecha          | `A`   |
| Girar a la izquierda          | `E`   |
| Girar a la derecha            | `R`   |
| Subir / saltar                | `Espacio` |
| Bajar                         | `L`   |
| Construir bloque              | `J`   |
| Destruir bloque               | `M`   |
| Cambiar de cámara             | `P`   |
| Cambiar de modo               | `O`   |

### Modos de juego (`O`)

| Modo            | Descripción |
|-----------------|-------------|
| **Construcción** | Vuelas libremente (sin colisiones) y puedes colocar y destruir bloques. |
| **Normal**       | Caminas sobre el terreno: subes escalones de un bloque y no atraviesas bloques. |
| **Espectador**   | Tu personaje se oculta y recorres el mapa sin construir ni destruir. |

### Cámaras (`P`)

Primera persona → Tercera persona → Cámara libre (con mouse).

## 📁 Estructura del proyecto

```
Celestia-craft/
├── game.py          # Ventana principal, pantalla de carga, victoria y muerte
├── hero.py          # Personaje: movimiento, cámaras, modos y controles
├── mapmanager.py    # Carga y administración de bloques, pinchos y banderas
├── map_gen.py       # Genera land.txt (montañas, valle y caminos)
├── land.txt         # Mapa generado (altura de cada columna de bloques)
├── block / block.png# Modelo y textura del bloque
└── *.png            # Logo de la pantalla de carga
```

## 🗺️ Mapa

El mapa mide **20 × 42** columnas:

| Zona        | Filas (y) | Altura máxima | Notas |
|-------------|-----------|---------------|-------|
| Montaña 1   | 0 – 9     | 8             | Camino con 5 corredores, bandera roja, meta del juego |
| Valle       | 10 – 19   | 1             | Zona de aparición del jugador |
| Montaña 2   | 20 – 41   | 14            | Más grande, con camino en espiral y bandera azul |

Puedes modificar `map_gen.py` para diseñar tus propios niveles y volver a ejecutarlo.

## 🚧 Próximas mejoras

- [ ] Meta también en la Montaña 2
- [ ] Más tipos de bloques y texturas
- [ ] Guardado de mundos
- [ ] Música y efectos de sonido
- [ ] Contador de tiempo y de muertes
- [ ] Más niveles

## 🤝 Contribuir

1. Haz un fork del proyecto
2. Crea una rama: `git checkout -b mi-mejora`
3. Haz commit: `git commit -m "Agrega mi mejora"`
4. Sube la rama: `git push origin mi-mejora`
5. Abre un Pull Request

## 👤 Autor

**Axel** — [GitHub](https://github.com/axprbo-source)

---

<sub>Celestia-Craft es un proyecto independiente y no está afiliado, respaldado ni asociado con Mojang Studios, Microsoft ni los creadores de Celeste.</sub>
