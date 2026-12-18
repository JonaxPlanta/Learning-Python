import numpy as np  #List manager
import matplotlib.pyplot as plt  #Graphics builder
 
reactions = {  #Reactions dictionary
    "A": {
        "name": "Cyclopropane Isomerization (500 °C)",
        "reagent": "C3H6 (Cyclopropane)",
        "product": "C3H6 (Propene)",
        "constant": 6.7e-4
    },
    "B": {
        "name": "Methyl Isocyanide Isomerization (199 °C)",
        "reagent": "CH3NC (Methyl Isocyanide)",
        "product": "CH3CN (Acetonitrile)",
        "constant": 5.2e-5
    },
    "C": {
        "name": "Iodine-131 Decay",
        "reagent": "Iodine-131",
        "product": "Xenon-131",
        "constant": 1.0e-6
    }
}

print("REACTION CONCENTRATION GRAPHIC GENERATOR")

for reaction, data in reactions.items():  #Showing to user reactions
    print(f"Reaction Index {reaction}: {data["name"]} (k = {data["constant"]})")

def selection_function():
    selection = (input("Insert the reaction Index: ")).upper().strip()  #Receiving reaction from user

    if selection in reactions:
        print(f"Reaction {reactions[selection]["name"]} was found in dictionary!")

        while True:
            try:
                initial_concentration = float(input(f"Insert {reactions[selection]["reagent"]} concentration (mol/L): "))

                if initial_concentration <= 0:
                    print("Invalid input! Initial concentration is a positive number. eg.: 1, 1.5, 20.")
                    continue
                break

            except ValueError:
                print("Invalid input! Initial concentration is a positive number. eg.: 1, 1.5, 20.")
                continue
        while True:
                    try:
                        start_interval = float(input(f"Insert first time interval in the graphic (s): "))
                                    
                        if start_interval <= 0:
                            print("Invalid input! First interval is a positive number. eg.: 5, 4.9, 38.")
                            continue
                        break
        
                    except ValueError:
                        print("Invalid input! First interval is a positive number. eg.: 5, 4.9, 38.")
                        continue

        while True:
            try:
                end_interval = float(input(f"Insert last time interval in the graphic (s): "))
                            
                if end_interval <= start_interval:
                    print("Invalid input! Last interval must be greater than first interval. eg.: 5, 4.9, 38.")
                    continue
                break

            except ValueError:
                print("Invalid input! Last interval is a positive number. eg.: 5, 4.9, 38.")
                continue

        time = np.linspace(start_interval, end_interval, 100)  #Creating a time space with 100 points between 0 and the last interval selected

        reagent_concentration = initial_concentration * np.exp(-(reactions[selection]["constant"]) * time)  #First order decay: CA = C0 * e^(-k * t) (reagents)
        product_concentration = initial_concentration - reagent_concentration  #First order decay: CB = C0 - CA

        plt.plot(time, reagent_concentration, label=reactions[selection]["reagent"], color="green", linestyle="-") #x: time instants, Y: concentration of A per time
        plt.plot(time, product_concentration, label=reactions[selection]["product"], color="red", linestyle="--") #x: time instants, Y: concentration of B per time

        plt.xlabel("time (s)")
        plt.ylabel("concentration (mol/L)")
        plt.title(f"Concentrations per second in {reactions[selection]["name"]}")
        plt.legend()

        plt.show()  #Show the graphic

    else:
        print(f"Reaction {selection} was not found in dictionary! Select a valid reaction Index.")
        selection_function()

selection_function()  #Starting code...