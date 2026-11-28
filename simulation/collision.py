import math
import random

def avoid(rs):
  f = {r.id: [0.0, 0.0] for r in rs}
  near = []
  for i, a in enumerate(rs):
    for b in rs[i + 1:]:
      dx = a.x - b.x
      dy = a.y - b.y
      d = math.hypot(dx, dy)
      lim = (a.cr + b.cr) * 1.5
      if d >= lim:
        continue
      if d < 1e-6:
        an = random.uniform(0, math.tau)
        dx, dy, d = math.cos(an), math.sin(an), 1.0
      k = (lim - d) / lim
      ux = dx / d * k
      uy = dy / d * k
      f[a.id][0] += ux
      f[a.id][1] += uy
      f[b.id][0] -= ux
      f[b.id][1] -= uy
      near.append((a, b))
  return f, near
