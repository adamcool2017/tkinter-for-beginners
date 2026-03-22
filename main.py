# Import the tkinter library
import tkinter as tk

# Function that runs when the button is clicked
def say_hello():
    # Get the text entered in the input box
    name = entry.get()
    
    # Update the label to say hello with the name
    greeting_label.config(text=f"Hello, {name}!")

# Create the main window
window = tk.Tk()

# Set the title of the window
window.title("Name Greeter")

# Create a label asking for the user's name
prompt_label = tk.Label(window, text="What is your name?")
prompt_label.pack()

# Create an entry box where the user types their name
entry = tk.Entry(window)
entry.pack()

# Create a button that will trigger the say_hello function
hello_button = tk.Button(window, text="Submit", command=say_hello)
hello_button.pack()

# Create a label to display the greeting (initially empty)
greeting_label = tk.Label(window, text="")
greeting_label.pack()

# Start the GUI event loop (keeps the window open)
window.mainloop()