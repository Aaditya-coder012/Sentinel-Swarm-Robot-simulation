import math

def dist(a, b):
  return math.hypot(a[0] - b[0], a[1] - b[1])

def clamp(v, lo, hi):
  return max(lo, min(hi, v))

def inside(p, r):
  return r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3]
