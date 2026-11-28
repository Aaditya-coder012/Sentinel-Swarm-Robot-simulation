import math
from utils.geometry import inside

class Zone:
  def __init__(self, i, r):
    self.i = i
    self.r = r

  @property
  def c(self):
    return ((self.r[0] + self.r[2]) / 2, (self.r[1] + self.r[3]) / 2)

def make_zones(n, w, h):
  cols = math.ceil(math.sqrt(n))
  rows = math.ceil(n / cols)
  last = n - cols * (rows - 1)
  zs = []
  rh = h / rows
  for r in range(rows):
    m = cols if r < rows - 1 else last
    cw = w / m
    for c in range(m):
      zs.append(Zone(len(zs) + 1, (c * cw, r * rh, (c + 1) * cw, (r + 1) * rh)))
  return zs

def zone_at(zs, x, y):
  for z in zs:
    if inside((x, y), z.r):
      return z
  return min(zs, key=lambda z: math.hypot(z.c[0] - x, z.c[1] - y))
