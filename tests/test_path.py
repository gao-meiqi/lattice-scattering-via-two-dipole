import os
import sys

print("cwd =", os.getcwd())
print("file =", __file__)
print("sys.path =", sys.path)


from src.geometry.path import Path4D

path = Path4D()

path.show()
