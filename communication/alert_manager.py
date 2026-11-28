import time
from simulation.zone_manager import zone_at
from communication.sound_effects import trigger_alert_sound

class AlertManager:
  def __init__(self, log, pop):
    self.log = log
    self.pop = pop

  def fire(self, d, it, w):
    z = zone_at(w.zones, it.x, it.y)
    w.al += 1
    d.st = "ALERT"
    d.hold = 4.0
    rest = [r for r in w.robots if r is not d]
    for r in rest:
      if r.st != "ALERT":
        r.st = "RECEIVED"
        r.hold = 2.5
    w.fx.append({"d": d, "a": 0.0})
    
    # Trigger audio alarm
    trigger_alert_sound()
    
    self.log(f"Intruder {it.id} detected in Zone {z.i}!", "alert")
    self.log(f"{d.id} -> INTRUDER DETECTED, alert broadcast to all robots", "alert")
    if len(rest) <= 12:
      for r in rest:
        self.log(f"{r.id} acknowledged alert", "warn")
    else:
      self.log(f"{len(rest)} robots acknowledged alert", "warn")
    self.pop({"rid": d.id, "zone": z.i, "iid": it.id, "ts": time.strftime("%H:%M:%S")})
