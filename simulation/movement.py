import math
import random
from utils.geometry import clamp

def pick(z, m):
  x0, y0, x1, y1 = z.r
  return (random.uniform(x0 + m, x1 - m), random.uniform(y0 + m, y1 - m))

def step(r, dt, px, f):
  if r.t is None:
    r.t = pick(r.z, r.cr)
  dx = r.t[0] - r.x
  dy = r.t[1] - r.y
  d = math.hypot(dx, dy)
  sp = r.v * px
  if d <= sp * dt + 1:
    r.x, r.y = r.t
    r.t = pick(r.z, r.cr)
    return
  vx = dx / d * sp + f[0] * sp * 1.5
  vy = dy / d * sp + f[1] * sp * 1.5
  x0, y0, x1, y1 = r.z.r
  m = r.cr
  ux = r.x + vx * dt
  uy = r.y + vy * dt
  r.x = clamp(ux, x0 + m, x1 - m)
  r.y = clamp(uy, y0 + m, y1 - m)
  if r.x != ux or r.y != uy:
    r.t = pick(r.z, m)
  n = math.hypot(vx, vy) or 1
  r.hx = vx / n
  r.hy = vy / n
  if not r.tr or math.hypot(r.tr[-1][0] - r.x, r.tr[-1][1] - r.y) > 5:
    r.tr.append((r.x, r.y))
