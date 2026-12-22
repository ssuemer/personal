import random, json
import numpy as np
from scipy.ndimage import rotate

import matplotlib
matplotlib.use('TkAgg')

import matplotlib.pyplot as plt

N = 1000 # dataset size
D = 256 # image width and height
SD = 96 # square width and height
DATA_DIR = "./data"

def get_square(angle, intensity):
  sq = np.zeros((D, D))
  gap = (D - SD) // 2
  sq[gap : (D - gap), gap : (D - gap)] = intensity # sq saves base square
  sq = rotate(sq, angle=angle, reshape=False)
  return sq

def random_angle():
  return random.randint(0, 90)

def random_intensity():
  return random.randint(10, 255)

def main():
  log = []

  print(f"Generating {N} samples.")
  for i in range(N):
    ang, ints = random_angle(), random_intensity()
    sq = get_square(ang, ints)
    raw_name = f"{i}.npy"
    img_name = f"{i}.png"

    np.save(f"{DATA_DIR}/raw/{raw_name}", sq)
    plt.imsave(f"{DATA_DIR}/images/{img_name}", sq, cmap="gray")
    log.append((raw_name, ang, ints))

  print("Generating info file.")
  with open("./data/info.json", 'w') as f:
      json.dump(log, f, indent=4)

if __name__ == "__main__":
  main()
