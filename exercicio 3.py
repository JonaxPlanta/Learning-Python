molar_masses = {"H2O": 18.015, "NaCl": 58.44, "CO2": 44.01}  #Some molar masses

print("SUBSTANCE MOLES CALCULATOR")

formula = input("Substance formule (eg.: H2O, NaCl): ") #Receiving formule from user

if formula in molar_masses:  #Verifying if the substance is in dictionary
    print(f"The substance {formula} was found in dictionary!")

    while True:  #Verifying if the input is a number
        try:
            mass = float(input("Mass (g): "))  #Receiving mass from user
            moles = mass / molar_masses[formula]  #Mass to moles (n = m/M)
            
            print(f"Moles: {moles:.3f} mol")  #Results
            break  #Stopping
        except ValueError:
            print("Invalid input! Mass is a number. eg.: 18.015.")  #Starting again

else:
    print(f"The substance {formula} was not found in dictionary!")
