    
key_switch_camera = 'p'
key_switch_mode = 'o'#y
key_back="s"#y
key_left='d'#y
key_right='a'#y
key_forward='w'#y
key_up='space'#y
key_down='l'#y
key_turn_left='e'#y
key_turn_right='r'#y

key_build = 'j'#y
key_destroy = 'm' #y

class Hero():
    def __init__ (self,pos,land):
        self.land = land
        self.mode = "build"

        self.vuelomod = True

        self.hero = loader.loadModel("block")
        self.hero.setColor(0, 0, 0, 1)
        self.hero.setScale(0.3)
        self.hero.setPos(pos)
        self.hero.reparentTo(render)

        self.cameraBind()
        self.accept_events()

    def cameraBind(self):
        base.disableMouse()
        base.camera.reparentTo(self.hero)
        base.camera.setPos(0, 0, 1.5)
        base.camera.setHpr(180, 0, 0)
        self.cameraOn = "first"

    def cameraThird(self):
        base.disableMouse()
        base.camera.reparentTo(self.hero)
        base.camera.setPos(0, 8, 4)
        base.camera.setHpr(180, -20, 0)
        self.cameraOn = "third"

    def cameraUp(self):
        pos = self.hero.getPos()
        base.mouseInterfaceNode.setPos(-pos[1],-pos[0],-pos[2]-5)
        base.camera.reparentTo(render)
        base.enableMouse()
        self.cameraOn = "free"

    def changeView(self):
        if self.cameraOn == "first":
            self.cameraThird()
        elif self.cameraOn == "third":
            self.cameraUp()
        else:
            self.cameraBind()

    def getPos(self):
        return (round(self.hero.getX()), round(self.hero.getY()), round(self.hero.getZ()))

    def turn_left(self):
        self.hero.setH((self.hero.getH()+5)%360)

    def turn_right(self):
        self.hero.setH((self.hero.getH()-5)%360)

    def look_at(self,angle):
        x_from = round(self.hero.getX())
        y_from = round(self.hero.getY())
        z_from = round(self.hero.getZ())

        dx, dy = self.check_dir(angle)
        x_to = x_from + dx 
        y_to = y_from + dy
        return x_to, y_to, z_from

    def just_move(self, angle):
        pos = self.look_at(angle)
        self.hero.setPos(pos)

    def try_move(self,angle):
        pos = self.look_at(angle)
        if self.land.isEmpty(pos):
            pos =  self.land.findhighestEmpty(pos)
            self.hero.setPos(pos)
        else:
            pos = pos [0],pos[1],pos[2]+1
            if self.land.isEmpty(pos):
                self.hero.setPos(pos)

    def move_to(self,angle):
        if self.mode == "normal":
            self.try_move(angle)
        else:
            self.just_move(angle)

    def check_dir(self,angle):
        if angle >=0 and angle <=20:
            return (0 , -1)
        elif angle >=21 and angle <=65:
            return (1,-1)
        elif angle >=66 and angle <= 110:
            return (1, 0)
        elif angle >=111 and angle <=155:
            return (1,1)
        elif angle >=156 and angle <=200:
            return (0,1) 
        elif angle >=201 and angle <=245:
            return (-1,1)
        elif angle >=246 and angle <=290:
            return (-1,0)
        elif angle >=291 and angle  <=335:
            return (-1,-1)
        else:
            return (0,-1)

    def forward(self):
        angle = (self.hero.getH()) % 360 
        self.move_to(angle)
    
    def back(self):
        angle = (self.hero.getH()+180) % 360 
        self.move_to(angle)

    def left(self):
        angle = (self.hero.getH()+90) % 360 
        self.move_to(angle)
    def right(self):
        angle = (self.hero.getH()+270)%360
        self.move_to(angle)

    def up(self):
        self.hero.setZ(self.hero.getZ()+1)

    def down(self):
        new_z = self.hero.getZ() - 1
        pos = (round(self.hero.getX()), round(self.hero.getY()), round(new_z))
        if self.mode == "spectator" or self.land.isEmpty(pos):
            self.hero.setZ(new_z)

    def respawn(self, pos):
        self.hero.setPos(pos)

    def changeMode(self):
        if self.mode == "build":
            self.mode = "normal"
        elif self.mode == "normal":
            self.mode = "spectator"
            self.hero.hide()
        else:
            self.mode = "build"
            self.hero.show()

    def build(self):
        if self.mode == "spectator":
            return
        angle = self.hero.getH()%360
        pos = self.look_at(angle)
        if self.mode == "build":
            self.land.addBlock(pos)
        else:
            self.land.buildBlock(pos)

    def destroy(self):
        if self.mode == "spectator":
            return
        angle  = self.hero.getH()%360
        pos = self.look_at(angle)
        self.land.delBlock(pos)

    def accept_events(self):
        base.accept(key_turn_left,self.turn_left)
        base.accept(key_turn_left+"-repeat",self.turn_left)

        base.accept(key_turn_right,self.turn_right)
        base.accept(key_turn_right+"-repeat",self.turn_right)

        base.accept(key_forward,self.forward)
        base.accept(key_forward+ '-repeat', self.forward)
        base.accept(key_back,self.back)
        base.accept(key_back+"-repeat",self.back)
        base.accept(key_left,self.left)
        base.accept(key_left+'-repeat',self.left)
        base.accept(key_right,self.right)
        base.accept(key_right+'-repeat',self.right)

        base.accept(key_up,self.up)
        base.accept(key_up+'-repeat',self.up)

        base.accept(key_down,self.down)
        base.accept(key_down+'-repeat',self.down)

        base.accept(key_switch_camera,self.changeView)

        base.accept(key_switch_mode,self.changeMode)

        base.accept(key_build,self.build)

        base.accept(key_destroy,self.destroy)

    


