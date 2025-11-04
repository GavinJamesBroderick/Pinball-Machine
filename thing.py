'''thing.py
gavin broderick
CS152 
Lab Assignment
is a modular for the main pinball.py file
HOW TO RUN
does not need to be run

'''
from graphics import *

class Thing:
    '''Attributes'''
    def __init__(self, win, obj_type, x0=0, y0=0):
        self.win = win
        self.type = obj_type
        self.x0 = x0
        self.y0 = y0
        self.dx = 0  # x velocity
        self.dy = 0  # y velocity
        self.ddx = 0  # x acceleration
        self.ddy = 0  # y acceleration
        self.vis = []  # list of graphics objects
        self.drawn = False

    def draw(self):
        """Draw all visualization objects"""
        if not self.drawn:
            for obj in self.vis:
                obj.draw(self.win)
            self.drawn = True

    def undraw(self):
        """Undraw all visualization objects"""
        if self.drawn:
            for obj in self.vis:
                obj.undraw()
            self.drawn = False

    def setPosition(self, x, y):
        """Move object to new position"""
        dx = x - self.x0
        dy = y - self.y0
        self.x0 = x
        self.y0 = y
        for obj in self.vis:
            obj.move(dx, dy)

    def setColor(self, color):
        """Set color of all graphics objects"""
        for obj in self.vis:
            obj.setFill(color)
            obj.setOutline(color)

    def getType(self):
        return self.type

    def setVelocity(self, dx, dy):
        self.dx = dx
        self.dy = dy

    def setAcceleration(self, ddx, ddy):
        self.ddx = ddx
        self.ddy = ddy

    def update(self, dt):
        """Update position based on physics"""
        self.x0 += self.dx * dt + 0.5 * self.ddx * (dt**2)
        self.y0 += self.dy * dt + 0.5 * self.ddy * (dt**2)
        self.dx += self.ddx * dt
        self.dy += self.ddy * dt
        self.setPosition(self.x0, self.y0)
    def getX(self):
        """Return current x-coordinate"""
        return self.x0

    def getY(self):
        """Return current y-coordinate"""
        return self.y0