import math
import random
from utils.geometry import clamp

class Intruder:
  def __init__(self, i, x, y, mv):
    self.id = f"I-{i:03d}"
    self.x = x
    self.y = y
    self.mv = mv
    self.a = random.uniform(0, math.tau)
    self.sp = random.uniform(20, 45)
    self.found = False
    self.age = 0.0

  def tick(self, dt, w, h):
    if not self.mv or self.found:
      return
    self.a += random.uniform(-2, 2) * dt
    nx = self.x + math.cos(self.a) * self.sp * dt
    ny = self.y + math.sin(self.a) * self.sp * dt
    cx = clamp(nx, 10, w - 10)
    cy = clamp(ny, 10, h - 10)
    if cx != nx or cy != ny:
      self.a += math.pi
    self.x = cx
    self.y = cy
