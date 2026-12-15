from pyscript import document

elements = {
    "H": "Hydrogen",
    "O": "Oxygen",
    "C": "Carbon",
    "N": "Nitrogen",
    "Na": "Sodium",
    "Cl": "Chlorine",
    "Fe": "Iron",
    "Au": "Gold",
    "Ag": "Silver",
    "He": "Helium"
}


def check_element(e):
    symbol = document.getElementById("element").value.strip()

    if symbol in elements:
        document.getElementById("result").innerHTML = (
            "Element Found: " + elements[symbol]
        )
    else:
        document.getElementById("result").innerHTML = (
            "Element not found. Please try again."
        )

