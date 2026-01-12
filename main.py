from pyscript import display, document 

def temperature(e):
    document.getElementById("output").innerHTML = ""
    temp = float(document.getElementById("input1").value)

    if temp >= 37.6 :
        display(f'You have fever!', target="output")
    elif temp == 37.5:
        display(f'You might get a fever!', target="output")
    else:   
        display(f'You dont have a fever!', target="output")
