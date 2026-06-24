import sys
print(f"python {sys.version}")

import numpy as np
print(f"Numpy {np.__version__}")
a = np.array([1,2,3])
print(f"Vector: {a}, dot product with itself: {np.dot(a, a)}")