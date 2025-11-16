import tkinter
from datetime import datetime
from tkinter import messagebox, END

# Create a Basic Window
window = tkinter.Tk()
window.title("Typing Speed Test")
window.config(padx=20, pady=20, background="green", highlightthickness=1)

# define a dictionary to save characters and time.
time_char = {}

###  Define a event detector
# If an event occurs get a time stamp
# Add the characters which was typed, together with the timestamp as a key:value pair to the time dict.
def key_detect(event):
    if event:
        event_type = event.keysym
        if event_type != "BackSpace":
            now = datetime.now()
            seconds = now.timestamp()
            time_char[event] = seconds
        elif event_type == "BackSpace" and len(time_char) > 0:
            time_char.popitem()  # removes the last event:time pair from dict when backspace is pressed and when the
            # dictionary has entries

#### Get Time and calculate the speed in seconds.
def get_time():
    try:
        first = list(time_char)[0] # gets first key from time dict.
        last = list(time_char)[-1] # gets last key from time dict.
        diff = round(float(time_char[last]) - float(time_char[first]),2) # calculate the difference between start and stop time
        # show message with the time it took to write the text.
        messagebox.showinfo(title="Your Typing Speed", message=f"Your Typing speed is {diff} seconds.")
        print(time_char)
    except IndexError:
        time_char["Time"] = 0
        messagebox.showinfo(title="Your Typing Speed", message=f"Your Typing speed is {time_char['Time']} seconds.")


# Clear the time dictionary
def clear_time():
    time_char.clear()
    textbox.delete('1.0', END)

window.bind("<Key>", key_detect) # Get the window to detect key presses

textbox = tkinter.Text(height=30, width=50,) # create a textbox to write the text
textbox.grid(row =0, column = 0, columnspan = 2)

# Create Button to get the time
time_button = tkinter.Button(text="What's my TIME?", command=get_time, highlightthickness=0)
time_button.grid(row= 1, column=0)

# Create Button to reset the time dict.
repeat_button = tkinter.Button(text="Not Fast Enough? Try Again!", command=clear_time, highlightthickness=0)
repeat_button.grid(row= 1, column=1)


window.mainloop()