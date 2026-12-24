import torch
import random
from matplotlib import pyplot as plt
from tqdm import tqdm

def main():
  for i, f in index_to_shape.items():
    print(f"Running {f.__name__} {N} times")
    for j in tqdm(range(N)):
      shp = f()
      plt.imsave(f"./data/{i}/{j}.png", shp.detach().cpu().numpy(), cmap="gray")

N = 350 # number of datapoints to generate per class
D = 256 # image width and height

def gen_square():
  """
  Generates a square with a fixed sidelength and a random coordinate
  for its upper left vertex.
  """
  W = 64
  sq = torch.zeros((D, D))
  r, c = random.randint(0, D - W - 1), random.randint(0, D - W - 1)
  sq[r : (r + W), c : (c + W)] = 1.0
  return sq

def gen_circle():
  """
  Generates a circle with a fixed radius and a random coordinate
  for its center.
  """
  R = 32
  r, c = random.randint(R, D - R), random.randint(R, D - R)

  y = torch.arange(D)[:, None]
  x = torch.arange(D)[None, :]

  mask = (y - r)**2 + (x - c)**2 <= R**2
  return mask.float()

def gen_triangle():
  """
  Generates a triangle where each vertex has a random coordinate.
  Does not check whether the three vertices are collinear or not as
  this event has negligible probability.
  """
  y = torch.arange(D)[:, None]
  x = torch.arange(D)[None, :]

  v1 = random.randint(0, D), random.randint(0, D)
  v2 = random.randint(0, D), random.randint(0, D)
  v3 = random.randint(0, D), random.randint(0, D)

  def cross(a, b):
    r1, c1 = a
    r2, c2 = b
    return (c2 - c1) * (y - r1) - (r2 - r1) * (x - c1)

  d1 = cross(v1, v2)
  d2 = cross(v2, v3)
  d3 = cross(v3, v1)

  mask = (
    ((d1 >= 0) & (d2 >= 0) & (d3 >= 0)) |
    ((d1 <= 0) & (d2 <= 0) & (d3 <= 0))
  )

  return mask.float()

index_to_shape = {
   0: gen_square,
   1: gen_circle,
   2: gen_triangle
}

if __name__ == "__main__":
  main()