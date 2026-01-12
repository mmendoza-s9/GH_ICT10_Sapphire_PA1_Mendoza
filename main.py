from pyscript import display, document 

def temperature(e):
    document.getElementById("output").innerHTML = ""
    temp = float(document.getElementById("input1").value)

    if temp <= 37.5:
        display(f'You are not sick!', target="output")
    elif temp >= 36.5:
        display(f'You might get sick!', target="output")
    else:   
        display(f'You are sick!', target="output")
