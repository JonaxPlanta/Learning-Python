import numpy as np  #List manager
import matplotlib.pyplot as plt  #Graphics builder

instant = np.linspace(0, 10, 100)  #Creating a time space with 100 points between 0 and 10

concentration = 1.0 * np.exp(-1.5 * instant)  #First order decay C = C0 * e^(-k * t)

plt.plot(instant, concentration)  #x: time instants, Y: concentration per time

plt.xlabel("time (s)")
plt.ylabel("concentration (mol/L)")
plt.title("Concentration of reagent in 1º order reaction")

plt.show()  #Graphic
