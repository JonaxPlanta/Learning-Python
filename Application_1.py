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

def main():
    selection = (input("Insert the reaction Index: ")).upper().strip()  #Receiving reaction from user

    if selection in reactions:
        print(f"Reaction {reactions[selection]["name"]} was found in dictionary!")

        while True:
            try:
                initial_concentration = float(input(f"Insert {reactions[selection]["reagent"]} concentration (mol/L): "))

                if initial_concentration <= 0:
                    print("Invalid input! Initial concentration must be a positive number.")
                    continue
                break

            except ValueError:
                print("Invalid input! Initial concentration must be a number.")
                continue
        while True:
                    try:
                        start_time = float(input(f"Insert first point of X axis (s): "))
                                    
                        if start_time <= 0:
                            print("Invalid input! First point must be a positive number.")
                            continue
                        break
        
                    except ValueError:
                        print("Invalid input! First point must be a number.")
                        continue

        while True:
            try:
                end_time = float(input(f"Insert last point of X axis (s): "))
                            
                if end_time <= start_time:
                    print("Invalid input! Last point must be greater than first point.")
                    continue
                break

            except ValueError:
                print("Invalid input! Last interval must be a number.")
                continue

        time = np.linspace(start_time, end_time, 100)  #Creating a time space with 100 points between 0 and the last interval selected

        reagent_concentration = initial_concentration * np.exp(-(reactions[selection]["constant"]) * time)  #First order decay: CA = C0 * e^(-k * t) (reagents)
        product_concentration = initial_concentration - reagent_concentration  #First order decay: CB = C0 - CA

        plt.plot(time, reagent_concentration, label=reactions[selection]["reagent"], color="green", linestyle="-") #x: time instants, Y: concentration of A per time
        plt.plot(time, product_concentration, label=reactions[selection]["product"], color="red", linestyle="--") #x: time instants, Y: concentration of B per time

        plt.xlabel("time (s)")
        plt.ylabel("concentration (mol/L)")
        plt.title(f"Concentrations per second in {reactions[selection]["name"]}")
        plt.legend()

        plt.show()

    else:
        print(f"Reaction {selection} was not found in dictionary! Select a valid reaction Index.")
        main()

main()