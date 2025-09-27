import numpy as np
import scipy as stats
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
#In class Exercise

#part c
Weight = np.array([.022,.032,.042,.052,.062,.072,.082,.092,.102,.112])
Force = Weight * 9.81  
ydata = np.array([1,1.666,2.266,3.066,3.816,4.416,5.016,5.566,6.216,6.966])
N=10
slope, intercept = np.polyfit(Force, ydata, 1)
yfit = intercept + slope * Force




plt.scatter(Force,ydata)
plt.plot(Force,intercept + slope*Force)
plt.xlabel("Force")
plt.ylabel("Y Deflection")
plt.title("Force vs Y Deflection")


#part d
Delta = N * np.sum(Force**2) - (np.sum(Force))**2
d = ydata - yfit
Sy = np.sqrt(np.sum(d**2) / (N - 2))

SDa1 = np.sqrt(N * Sy**2 / Delta)
SDa0 = np.sqrt(np.sum(Force**2) * Sy**2 / Delta)
t= 2.306 #95% confidence N-2 = df = 8 from table
y_upper = (slope + t*SDa1)*Force + (intercept + t*SDa0)
y_lower = (slope - t*SDa1)*Force + (intercept - t*SDa0)

plt.plot(Force, y_upper, color='green')#upper bound
plt.plot(Force, y_lower, color='orange')#lower bound
