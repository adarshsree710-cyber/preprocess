from preprocessing.minmaxscaler import MinMaxScaler
import numpy as np
X=np.array([[1],[2],[3],[4],[5]])
print(" minmaxscaler")
print(MinMaxScaler(X))

from preprocessing.standardscale import StandardScale
import numpy as np
print(" standardscale")
print(StandardScale(X))
