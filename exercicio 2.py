molar_masses = {"H2O": 18.015, "NaCl": 58.44, "CO2": 44.01}  #Molar masses dictionary

print("SUBSTANCE MOLES CALCULATOR")

formula = input("Substance formule (eg.: H2O, NaCl): ") #Receiving formule from user

if formula in molar_masses:  #Verifying if the substance is in dictionary
    print(f"The substance {formula} was found in dictionary!")
    mass = float(input("Mass (g): "))  #Receiving mass from user

    moles = mass / molar_masses[formula]  #Mass to moles (n = m/M)

    print(f"Moles: {moles:.3f} mol")  #Results
else:
    print(f"The substance {formula} was not found in dictionary!")