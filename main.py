from pyscript import document, display

def general_weighted_average(e):
    first_name = document.getElementById("input_Fname").value
    last_name = document.getElementById("input_Lname").value

    #The inputted "first_name" and "last_name" is what will be displayed in "student_info"

    display(f'Name: {first_name} {last_name}', target="student_info")

    science = float(document.getElementById("input1").value)
    math = float(document.getElementById("input2").value)
    english = float(document.getElementById("input3").value)
    filipino = float(document.getElementById("input4").value)
    ict = float(document.getElementById("input5").value)
    pe = float(document.getElementById("input6").value)

    subjects = ["Science", "Math", "English", "Filipino", "ICT", "PE"]

    summary = f""" {subjects[0]}: {science:.0f}
    {subjects[1]}: {math:.0f}
    {subjects[2]}: {english:.0f}
    {subjects[3]}: {filipino:.0f}
    {subjects[4]}: {ict:.0f}
    {subjects[5]}: {pe:.0f}
"""

    #from document.getElementById, the values will be assigned to its python variable and then be displayed in "summary"

    display(summary, target="summary")

    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1

    gwa = weighted_sum / total_units

    #The value from document.getElementById is multiplied to its units and added all together for "weighted_sum". Then with the "weighted_sum" solved for it is then divided by "total_units" and then displayed in "output".

    display(f'Your general weighted average is {gwa:.2f}', target='output')