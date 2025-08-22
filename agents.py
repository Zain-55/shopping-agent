import os
import requests

def get_shopping_suggestion(query):
    # Yeh dummy API call hai — replace karo apne logic se
    # Ya AI se suggestion generate karo

    # Example static suggestion
    if "mobile" in query.lower():
        return "Samsung Galaxy A35 acha option hai budget ke liye."
    elif "laptop" in query.lower():
        return "HP Pavilion Ryzen 5 best hai under 1 lac."
    else:
        return "Is item ke liye mujhe zyada info nahi mil rahi."
