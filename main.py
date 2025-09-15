0# working iwth numbers
from pyscript import display, document


def solving_area(e):
    document.getElementById('output').innerHTML = " "
    a = int(document.getElementById('ainput').value) # collecting value from an input field
    b = int(document.getElementById('binput').value )
    h = int(document.getElementById('hinput').value)
    # int converts everything into an integer before computing
    area = (a + b) / 2 * h # formula for the area of a trapezoid

    display(f'The area of the trapezoid is {area}', target='output')