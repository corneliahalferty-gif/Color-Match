import random
import ipywidgets as widgets
from IPython.display import display

colors = ["red", "blue", "green", "yellow", "purple", "orange"]
current_color = ""

# Widgets
color_word = widgets.HTML()
message = widgets.HTML()
next_button = widgets.Button(description="Next Round")

buttons = [widgets.Button(layout=widgets.Layout(width="90px", height="90px")) for _ in range(4)]

def new_round(b=None):
    global current_color
    
    message.value = ""
    
    options = random.sample(colors, 4)
    current_color = random.choice(options)
    
    color_word.value = f"<h1 style='color:{current_color}'>{current_color.upper()}</h1>"
    
    for i in range(4):
        buttons[i].style.button_color = options[i]
        buttons[i].description = ""
        buttons[i].on_click(lambda btn, c=options[i]: check_answer(c))

def check_answer(selected):
    if selected == current_color:
        message.value = "<h2 style='color:green;'>✅ Correct!</h2>"
    else:
        message.value = "<h2 style='color:red;'>❌ Try Again!</h2>"

next_button.on_click(new_round)

# Display game
display(widgets.HTML("<h2>🎨 Color Match Game</h2>"))
display(widgets.HTML("<p>Click the color that matches the word!</p>"))
display(color_word)
display(widgets.HBox(buttons))
display(message)
display(next_button)

new_round()
