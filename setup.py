from setuptools import setup

setup(
    name="montana_game",
    options={
        "build_apps": {
            # Aplicacion con ventana grafica (no consola)
            "gui_apps": {
                "montana_game": "game.py",
            },
            # Archivos del juego que deben ir dentro del ejecutable
            "include_patterns": [
                "block.egg",
                "block.png",
                "land.txt",
                "*.py",
                "*.png",
            ],
            "plugins": [
                "pandagl",
                "p3openal_audio",
            ],
            # Plataforma objetivo
            "platforms": ["win_amd64"],
        }
    },
)
