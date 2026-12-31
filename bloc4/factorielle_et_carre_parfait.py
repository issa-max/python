
def factorielle(n):
    i = 1
    for j in range(1, n + 1):
        i = i * j
    return i

def est_carre_parfait(nombre):
  if nombre < 0:
    return False
  i = 0
  while i * i <= nombre:
    if i * i == nombre:
      return True
    i += 1
  return False