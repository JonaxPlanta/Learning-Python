import numpy as np  #List manager
import matplotlib.pyplot as plt  #Graphics builder

#Reactions dictionary
reactions = {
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

#Select and verify reaction
def verify_reaction():
    while True:
        choosen_reaction = (input("Insert the reaction Index: ")).upper().strip()  #Receiving reaction from user

        if choosen_reaction in reactions:  #Is in dictionary?
            print(f'Reaction {reactions[choosen_reaction]["name"]} was found in dictionary!')
            return choosen_reaction  #Yes, return reaction
        
        print(f'Reaction {choosen_reaction} was not found in dictionary! Select a valid reaction Index.')  #No, ask again

#Input and verify parameters
def verify_parameter(limiter, insert_message, error_message_1, error_message_2, inclusive):
     while True:
        try:
            parameter = float(input(insert_message)) #Receiving parameter from user

        except ValueError:  #Is not a number? Ask again
            print(error_message_1)

        if parameter > limiter or (inclusive and parameter == limiter):  #Greater (or equal, if inclusive is true) than limiter? Return parameter
            return parameter
    
        print(error_message_2)  #Not greater (or equal, if inclusive is true)? Ask again

def graphic(choosen_reaction, initial_concentration, start_time, end_time):
    time = np.linspace(start_time, end_time, 100)  #Creating a time space with 100 points between 0 and the last interval selected
     
    reagent_concentration = initial_concentration * np.exp(-(reactions[choosen_reaction]["constant"]) * time)  #First order decay: CA = C0 * e^(-k * t) (reagents)
    product_concentration = initial_concentration - reagent_concentration  #First order decay: CB = C0 - CA

    plt.plot(time, reagent_concentration, label=reactions[choosen_reaction]["reagent"], color="green", linestyle="-") #x: time instants, Y: concentration of A per time
    plt.plot(time, product_concentration, label=reactions[choosen_reaction]["product"], color="red", linestyle="--") #x: time instants, Y: concentration of B per time

    #Adding labels, title and legend (using styles)
    plt.xlabel("time (s)")
    plt.ylabel("concentration (mol/L)")
    plt.title(f'Concentrations per second in {reactions[choosen_reaction]["name"]}')
    plt.legend()

    plt.show()  #Showing graphic

#Main function
def main():
    print("REACTION CONCENTRATION GRAPHIC GENERATOR")

    for reaction, data in reactions.items():  #Showing to user reactions
        print(f'Reaction Index {reaction}: {data["name"]} (k = {data["constant"]})')

    choosen_reaction = verify_reaction()  #Choose reaction
    
    initial_concentration = verify_parameter(0, f'Insert {reactions[choosen_reaction]["reagent"]} concentration (mol/L): ', "Invalid input! Initial concentration must be a number.", "Invalid input! Initial concentration must be a positive number.", False)  #Type initial concentration
    
    start_time = verify_parameter(0, f'Insert first point of X axis (s): ', "Invalid input! First point must be a number.", "Invalid input! First point must be zero or a positive number.", True)  #Type start point
    
    end_time = verify_parameter(start_time, f'Insert last point of X axis (s): ', "Invalid input! Last point must be a number.", "Invalid input! Last point must be greater than the first point.", False)  #Type end point

    graphic(choosen_reaction, initial_concentration, start_time, end_time)  #Draw the graphic

if __name__ == "__main__":  #Start main function when code is run
    main()