from direct.showbase.ShowBase import ShowBase
from direct.gui.OnscreenText import OnscreenText
from direct.gui.DirectGui import DirectFrame
from panda3d.core import TransparencyAttrib, CardMaker, Texture, TextureStage
from mapmanager import Mapmanager
from hero import Hero

PEAK_XY   = {(9, 0), (10, 0)}          # cima montana 1 (bandera roja)
START_POS = (10, 13, 2)                 # valle entre las dos montanas

LOGO_FILE = "Celeste-Inspired Mountain Logo with Flag and Clouds.png"

SPIKE_POSITIONS = [
    # Montana 1
    (5,  9, 4),
    (3,  6, 6),
    (9,  5, 6),
    (15, 2, 8),
    # Montana 2
    (12, 25, 7),
    (16, 27, 9),
    (11, 30, 12),
]

class Game(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self._showSplash()
        taskMgr.doMethodLater(0.05, self._loadGame, "loadGame")

    def _showSplash(self):
        self._splash = DirectFrame(
            frameColor=(0.06, 0.06, 0.10, 1),
            frameSize=(-2, 2, -2, 2),
            parent=render2d,
        )
        from direct.gui.OnscreenImage import OnscreenImage
        self._logo_img = OnscreenImage(
            image=LOGO_FILE,
            pos=(0, 0, 0.18),
            scale=0.55,
            parent=aspect2d,
        )
        self._logo_img.setTransparency(TransparencyAttrib.MAlpha)
        self._loading_text = OnscreenText(
            text="Cargando...",
            pos=(0, -0.72), scale=0.07,
            fg=(1, 1, 1, 1), shadow=(0, 0, 0, 1),
            parent=aspect2d,
        )
        self._dots = 0

    def _animateDots(self, task):
        self._dots = (self._dots + 1) % 4
        self._loading_text.setText("Cargando" + "." * self._dots)
        return task.cont

    def _loadGame(self, task):
        taskMgr.add(self._animateDots, "dots")
        self.land = Mapmanager()
        self.land.loadLand("land.txt")
        self.hero = Hero(START_POS, self.land)
        base.camLens.setFov(90)

        for sp in SPIKE_POSITIONS:
            self.land.addSpike(sp)

        self.land.addFlag((10, 0, 8), color=(1, 0.1, 0.1, 1))
        self.land.addFlag((10, 32, 14), color=(0.0, 0.35, 1.0, 1))

        self.won  = False
        self._death_text = None

        # cerrar splash
        taskMgr.remove("dots")
        self._loading_text.destroy()
        self._logo_img.destroy()
        self._splash.destroy()

        taskMgr.add(self.checkEvents, "checkEvents")
        return task.done

    def checkEvents(self, task):
        if self.won:
            return task.done

        hx, hy, hz = self.hero.getPos()

        # victoria: llegar a la cima de la montana 1
        if (hx, hy) in PEAK_XY and hz >= 9:
            self.won = True
            OnscreenText(
                text="¡Llegaste a la cima!",
                pos=(0, 0), scale=0.13,
                fg=(1, 1, 0, 1), shadow=(0, 0, 0, 1),
            )
            return task.done

        # muerte: pisar un pincho
        if self.land.isSpike((hx, hy)):
            self.hero.respawn(START_POS)
            self._showDeathMsg()

        return task.cont

    def _showDeathMsg(self):
        if self._death_text:
            self._death_text.destroy()
        self._death_text = OnscreenText(
            text="¡Tocaste un pincho!",
            pos=(0, 0.3), scale=0.10,
            fg=(1, 0.2, 0.0, 1), shadow=(0, 0, 0, 1),
        )
        taskMgr.doMethodLater(2, self._clearDeathMsg, "clearDeath")

    def _clearDeathMsg(self, task):
        if self._death_text:
            self._death_text.destroy()
            self._death_text = None
        return task.done

game = Game()
game.run()
