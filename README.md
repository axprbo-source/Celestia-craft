<div align="center">

# 🌌 Celestia-Craft

**Un juego sandbox de mundo de bloques 3D, inspirado en Minecraft y hecho con Python.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Estado](https://img.shields.io/badge/estado-en%20desarrollo-orange)
![Licencia](https://img.shields.io/badge/licencia-MIT-green)

<!-- Reemplaza con una captura o GIF de tu juego -->
<!-- ![Celestia-Craft](docs/screenshot.png) -->

</div>

---

## 📖 Descripción

**Celestia-Craft** es un videojuego 3D en primera persona donde exploras un mundo hecho de bloques, recolectas recursos y construyes lo que imagines. Es un proyecto creado en Python con el objetivo de aprender desarrollo de videojuegos y gráficos 3D recreando las mecánicas básicas de los juegos de tipo sandbox.

## ✨ Características

- 🧱 Colocar y destruir bloques en tiempo real
- 🌍 Mundo 3D de bloques para explorar
- 🏃 Movimiento en primera persona: caminar, saltar y correr
- 🎒 Selección de distintos tipos de bloques
- 🎨 Texturas personalizadas
- 🔊 Efectos de sonido al interactuar con el mundo

> Edita esta lista para que coincida exactamente con lo que ya hace tu juego.

## 🛠️ Tecnologías

- **Python 3.10+**
- **Ursina Engine** (motor 3D) — cámbialo si usas Pygame, PyOpenGL u otro
- Pillow / NumPy (opcional, según tu código)

## 📦 Instalación

1. **Clona el repositorio**

   ```bash
   git clone https://github.com/TU-USUARIO/Celestia-craft.git
   cd Celestia-craft
   ```

2. **Crea y activa un entorno virtual** (recomendado)

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # Linux / macOS
   ```

3. **Instala las dependencias**

   ```bash
   pip install -r requirements.txt
   ```

   Si aún no tienes el archivo, puedes generarlo con:

   ```bash
   pip freeze > requirements.txt
   ```

## ▶️ Cómo jugar

```bash
python main.py
```

## 🎮 Controles

| Acción            | Control              |
|-------------------|----------------------|
| Moverse           | `W` `A` `S` `D`      |
| Mirar             | Mouse                |
| Saltar            | `Espacio`            |
| Correr            | `Shift`              |
| Destruir bloque   | Clic izquierdo       |
| Colocar bloque    | Clic derecho         |
| Cambiar de bloque | `1` – `9`            |
| Salir             | `Esc`                |

## 📁 Estructura del proyecto

```
Celestia-craft/
├── main.py             # Punto de entrada del juego
├── assets/             # Texturas, sonidos y modelos
├── requirements.txt    # Dependencias
└── README.md
```

> Ajusta el árbol a las carpetas y archivos reales de tu proyecto.

## 🗺️ Hoja de ruta

- [ ] Generación procedural de terreno y biomas
- [ ] Inventario completo y crafteo
- [ ] Guardado y carga de mundos
- [ ] Ciclo de día y noche
- [ ] Mobs y enemigos
- [ ] Multijugador

## 🤝 Contribuciones

¡Las ideas y mejoras son bienvenidas!

1. Haz un fork del proyecto
2. Crea una rama: `git checkout -b mi-mejora`
3. Haz commit de tus cambios: `git commit -m "Agrega mi mejora"`
4. Sube la rama: `git push origin mi-mejora`
5. Abre un Pull Request

## 📄 Licencia

Distribuido bajo la licencia **MIT**. Consulta el archivo `LICENSE` para más información.

## 👤 Autor

**Axel** — [GitHub](https://github.com/TU-USUARIO)

---

<sub>Celestia-Craft es un proyecto independiente y no está afiliado, respaldado ni asociado con Mojang Studios ni Microsoft.</sub>
