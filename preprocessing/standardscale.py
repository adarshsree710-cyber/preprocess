def StandardScale(y):
    import numpy as np
    z=(y-(np.mean(y)))/(np.std(y))
    return z