import math
from communication.alert_manager import AlertManager
from simulation.collision import avoid
from simulation.movement import step, pick

LIFE = 10.0

class Engine:
  def __init__(self, w, log, pop):
    self.w = w
    self.log = log
    self.am = AlertManager(log, pop)
    self.pc = {}

  def tick(self, dt):
    w = self.w
    w.t += dt
    f, near = avoid(w.robots)
    for r in w.robots:
      r.tick(dt)
      step(r, dt, w.px, f[r.id])
    for a, b in near:
      for r in (a, b):
        if r.cd <= 0:
          r.t = pick(r.z, r.cr)
          r.cd = 1.0
      k = (a.id, b.id)
      if w.t - self.pc.get(k, -99) > 6:
        self.pc[k] = w.t
        self.log(f"{a.id} and {b.id} adjusted course to avoid collision", "info")
    for it in list(w.intruders):
      if it.found:
        it.age += dt
        if it.age >= LIFE:
          w.intruders.remove(it)
          self.log(f"Intruder {it.id} neutralized", "ok")
        continue
      it.tick(dt, w.w, w.h)
      best = None
      for r in w.robots:
        d = math.hypot(r.x - it.x, r.y - it.y)
        if d <= r.dr and (best is None or d < best[0]):
          best = (d, r)
      if best:
        it.found = True
        self.am.fire(best[1], it, w)
    for x in w.fx:
      x["a"] += dt
    w.fx = [x for x in w.fx if x["a"] < 1.2]
