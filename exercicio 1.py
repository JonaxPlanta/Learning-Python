MOLAR_MASS = 18.015  #Water molar mass in g/mol

print("WATER MOLES CALCULATOR")

mass = float(input("Mass (g): "))  #Receiving mass from user
moles = mass / MOLAR_MASS  #Mass to moles (n = m/M)

print(f"Moles: {moles:.3f} mol")  #Results