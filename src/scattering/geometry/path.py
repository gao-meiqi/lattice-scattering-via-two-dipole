class Path4D:

    """
    Generate a off-axis lattice path in four-dimensional
    Euclidean space.

    Parameters
    ----------
    x,y,z,t : int

    Returns
    -------
    points : ndarray
    """

    def __init__(self):
        self.points = []

    def __repr__(self):
        return f"Path4D(n_points={len(self.points)})"
    
    def show(self):
        print(self.points)


###########
path = Path4D()
path.generate(3, 1, 2, 4)

print(path)
print(path.points)