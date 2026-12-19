from ctypes import alignment

import numpy as np  #List manager
import matplotlib.pyplot as plt  #Graphics builder

from rich.console import Console  #Console style
from rich.panel import Panel  #Console style

console = Console()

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

def read_reaction():
    """ Show reactions options, receive and verify if the reaction input is in dictionary """
    for reaction, data in reactions.items():  #Showing to user reactions
        print(f'Reaction Index {reaction}: {data["name"]} (k = {data["constant"]})')

    while True:
        chosen_reaction = (input("Insert the reaction Index: ")).upper().strip()  #Receiving reaction from user

        if chosen_reaction in reactions:  #Is in dictionary?
            print(f'Reaction {reactions[chosen_reaction]["name"]} was found in dictionary!')
            return chosen_reaction  #Yes, return reaction
        
        print(f'Reaction {chosen_reaction} was not found in dictionary! Select a valid reaction Index.')  #No, ask again

def read_parameter(name, limiter, input_message, inclusive):
    """ Receive a parameter name, verify if it is greater (or equal when inclusive is true) than limiter """
    while True:
        try:
            parameter = float(input(input_message)) #Receiving parameter from user

            if parameter > limiter or (inclusive and parameter == limiter):  #Greater (or equal, if inclusive is true) than limiter? Return parameter
                return parameter
                
            if inclusive:  #Not greater (or equal, if inclusive is true)? Ask again
                print(f'Invalid input! {name} must be a number greater or equal to {limiter}.')  
            else:
                print(f'Invalid input! {name} must be a number greater than {limiter}.')

        except ValueError:  #Is not a number? Ask again
            print(f'Invalid input! {name} must be a number.')

def draw(chosen_reaction, initial_concentration, start_time, end_time):
    """ Draw and show the graphic, setting the X and Y axis, title, labels and legend """
    time = np.linspace(start_time, end_time, 100)  #Creating a time space with 100 points between 0 and the last interval selected
     
    reagent_concentration = initial_concentration * np.exp(-(reactions[chosen_reaction]["constant"]) * time)  #First order decay: CA = C0 * e^(-k * t) (reagents)
    product_concentration = initial_concentration - reagent_concentration  #First order decay: CB = C0 - CA

    plt.plot(time, reagent_concentration, label=reactions[chosen_reaction]["reagent"], color="green", linestyle="-") #x: time instants, Y: concentration of A per time
    plt.plot(time, product_concentration, label=reactions[chosen_reaction]["product"], color="red", linestyle="--") #x: time instants, Y: concentration of B per time

    #Adding labels, title and legend (using styles)
    plt.xlabel("time (s)")
    plt.ylabel("concentration (mol/L)")
    plt.title(f'Concentrations per second in {reactions[chosen_reaction]["name"]}')
    plt.legend()

    plt.show()

def main():
    """ The main function run the code """
    console.print(Panel(
        "REACTION CONCENTRATION GRAPHIC GENERATOR",
        style="bold purple",
        expand=False,
        padding=(1, 4)
        ))

    chosen_reaction = read_reaction()  #Choose reaction
    
    initial_concentration = read_parameter(
        "Initial concentration",
        0, 
        f'Insert {reactions[chosen_reaction]["reagent"]} concentration (mol/L): ', 
        False
    )  #Type initial concentration
    
    start_time = read_parameter(
        "Start time point",
        0, 
        "Insert first point of X axis (s): ", 
        True
    )  #Type start point
    
    end_time = read_parameter(
        "End time point",
        start_time, 
        "Insert last point of X axis (s): ", 
        False
    )  #Type end point

    draw(chosen_reaction, initial_concentration, start_time, end_time)

if __name__ == "__main__":  #Start main function when code is run
    main()