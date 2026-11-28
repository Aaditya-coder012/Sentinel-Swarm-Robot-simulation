import random
from simulation.zone_manager import make_zones
from simulation.robot import Robot
from simulation.intruder import Intruder

class World:
  def __init__(self, w=1000, h=700, px=20):
    self.w = w
    self.h = h
    self.px = px
    self.t = 0.0
    self.reset()

  def reset(self):
    self.zones = []
    self.robots = []
    self.intruders = []
    self.fx = []
    self.ic = 0
    self.al = 0

  def deploy(self, n, vmin, vmax, dr):
    self.reset()
    self.zones = make_zones(n, self.w, self.h)
    self.robots = [Robot(i + 1, z, random.uniform(vmin, vmax), dr) for i, z in enumerate(self.zones)]

  def spawn(self, z=None):
    z = z or random.choice(self.zones)
    x0, y0, x1, y1 = z.r
    self.ic += 1
    it = Intruder(self.ic, random.uniform(x0 + 20, x1 - 20), random.uniform(y0 + 20, y1 - 20), random.random() < 0.6)
    self.intruders.append(it)
    return it, z

  def spawn_many(self, k):
    zs = random.sample(self.zones, min(k, len(self.zones)))
    zs += random.choices(self.zones, k=k - len(zs))
    return [self.spawn(z) for z in zs]
