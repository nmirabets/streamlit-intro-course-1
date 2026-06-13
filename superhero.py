"""
## Practice: Superhero Name Creator 🦸‍♂️🦸‍♀️

Let’s Create a Streamlit app that generates a unique superhero name based on the user’s inputs (e.g., favorite color, animal, and a random number). Users can also choose a superpower from a dropdown menu and display their superhero profile!

### **Exercise Steps**:

1. **Create Input Component**
    - Use `st.text_input` for their favorite color.
    - Use `st.text_input` for their favorite animal.
    - Use `st.number_input` for a random lucky number.
    - Use `st.selectbox` for selecting a superpower (e.g., flying, invisibility, super strength).
2. **Generate the Superhero Name**:
    - Combine inputs into a unique superhero name.
    - For example: `[Color] [Animal] of [Lucky Number]`
3. **Display the Superhero Profile**:
    - Display the superhero name.
    - Show the chosen superpower.
    - Optionally, display a cool "Superhero Motto."
4. **Bonus Challenge**:
    - Add a button to "Generate Random Superhero Catchphrase" and show a random quote from a predefined list.
"""

import random
import streamlit as st

st.title("Superhero Name Creator 🦸‍♂️🦸‍♀️")

color = st.text_input("Enter your favorite color:")
animal = st.text_input("Enter your favorite animal:")
lucky_number = st.number_input("Enter your lucky number:")
superpower = st.selectbox("Select your superpower:", ["flying", "invisibility", "super strength"])
# Choose a random motto from a list
motto_list = [
    "To protect and serve!",
    "For justice!",
    "To save the day!",
    "To fight for truth and freedom!",
    "To make the world a better place!",
]
superhero_motto = random.choice(motto_list)

if st.button("Generate Superhero Name") == True:
    superhero_name = f"{color} {animal} of {lucky_number}"
    st.write(f"Your superhero name is: {superhero_name}")
    st.write(f"Your superpower is: {superpower}")
    st.write(f"Your superhero motto is: {superhero_motto}")