# escribe aquí el código para crear y administrar el mapa
class Mapmanager():
    def __init__(self):
        self.model="block"
        self.texture = "block.png"
        self.colors = [
            (0.28, 0.16, 0.06, 1),  # z=0 tierra oscura
            (0.20, 0.52, 0.08, 1),  # z=1 pasto
            (0.48, 0.46, 0.44, 1),  # z=2 piedra clara
            (0.42, 0.40, 0.38, 1),  # z=3 piedra
            (0.36, 0.34, 0.33, 1),  # z=4 piedra oscura
            (0.40, 0.38, 0.36, 1),  # z=5 roca
            (0.54, 0.51, 0.48, 1),  # z=6 roca clara
            (0.75, 0.73, 0.71, 1),  # z=7 casi nieve
            (0.93, 0.96, 0.98, 1),  # z=8 nieve
        ]
        self.startNew()
        #self.addBlock((0,10,0))

    def startNew(self):
        self.land = render.attachNewNode("Land")
        self.blocks = set()
        self.spikes = set()

    def addBlock(self, position):
        pos = (int(position[0]), int(position[1]), int(position[2]))
        self.block=loader.loadModel(self.model)
        self.block.setTexture(loader.loadTexture(self.texture))
        self.block.setPos(position)
        self.color=self.getColor(pos[2])
        self.block.setColor(self.color)
        self.block.reparentTo(self.land)
        self.block.setTag('aire', str(pos))
        self.blocks.add(pos)

    def clear(self):
        self.land.removeNode()
        self.startNew()

    def getColor(self,z):
        if z<len(self.colors):
            return self.colors[z]
        else:
            return self.colors[len(self.colors)-1]

    def loadLand(self,filename):
        self.clear()
        with open(filename) as file:
            y=0
            for line in file:
                x=0
                line=line.split(' ')
                for z in line:
                    for z0 in range(int(z)+1):
                        block = self.addBlock((x,y,z0))
                    x+=1
                y+=1
        return x,y

    def isEmpty(self, pos):
        key = (int(pos[0]), int(pos[1]), int(pos[2]))
        return key not in self.blocks

    def findhighestEmpty(self, pos):
        x, y = int(pos[0]), int(pos[1])
        z = 1
        while not self.isEmpty((x, y, z)):
            z += 1
        return (x, y, z)

    def  findBlocks(self,pos):
        return self.land.findAllMatches("**/=aire="+str(pos))

    def addSpike(self, position):
        x, y, z = int(position[0]), int(position[1]), int(position[2])
        spike = loader.loadModel(self.model)
        spike.setScale(0.35, 0.35, 0.9)
        spike.setColor(1.0, 0.2, 0.0, 1)
        spike.setPos(x, y, z)
        spike.reparentTo(self.land)
        self.spikes.add((x, y))

    def isSpike(self, pos):
        return (int(pos[0]), int(pos[1])) in self.spikes

    def addFlag(self, position, color=(1, 0.1, 0.1, 1)):
        pole = loader.loadModel(self.model)
        pole.setScale(0.2, 0.2, 1.5)
        pole.setColor(0.8, 0.8, 0.8, 1)
        pole.setPos(position[0], position[1], position[2] + 1)
        pole.reparentTo(self.land)
        flag = loader.loadModel(self.model)
        flag.setScale(0.6, 0.1, 0.4)
        flag.setColor(*color)
        flag.setPos(position[0] + 0.3, position[1], position[2] + 2.5)
        flag.reparentTo(self.land)

    def buildBlock(self, pos):
        key = (int(pos[0]), int(pos[1]), int(pos[2]))
        for block in self.findBlocks(key):
            block.removeNode()
        self.blocks.discard(key)

    def delBlock(self, position):
        x, y, z = self.findhighestEmpty(position)
        pos = (x, y, z - 1)
        for block in self.findBlocks(pos):
            block.removeNode()
        self.blocks.discard(pos)
