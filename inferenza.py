import numpy as np 
import scipy.stats as stats 
import matplotlib.pyplot as plt 

K = 10 
N2 = 10 
K2= 3
N = np.arange(10,90)
hyper_tot = np.array([stats.hypergeom.pmf(K2,i,N2, K) for i in N])
#print(hyper_tot)
#print('media', np.mean(hyper_tot))
#print('varianza', np.std(hyper_tot))
max = np.max(hyper_tot)
plot1 = hyper_tot/max

print('max', np.max(hyper_tot))
plt.scatter(N, plot1)
plt.axhline(1, ls = '--')
plt.show()


