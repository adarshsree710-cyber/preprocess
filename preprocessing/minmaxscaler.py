def MinMaxScaler(x):
    import numpy as np
    v=x-min(x)/(max(x)-min(x))
    return v