from collections import deque

class Robot:
  def __init__(self, i, z, v, dr, cr=15):
    self.id = f"R-{i:02d}"
    self.z = z
    self.v = v
    self.dr = dr
    self.cr = cr
    self.x, self.y = z.c
    self.t = None
    self.st = "PATROL"
    self.hold = 0.0
    self.cd = 0.0
    self.hx = 1.0
    self.hy = 0.0
    self.tr = deque(maxlen=40)

  @property
  def p(self):
    return (self.x, self.y)

  def tick(self, dt):
    self.cd = max(0.0, self.cd - dt)
    if self.hold > 0:
      self.hold -= dt
      if self.hold <= 0:
        self.st = "PATROL"
