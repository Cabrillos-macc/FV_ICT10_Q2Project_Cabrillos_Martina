from pyscript import document, display 
def general_weighted_average(e):
    firstname = str(document.getElementById('first_name').value) 
    #This is a variable that is a string (str) that responds to the first_name id found in the page1.html file.
    #This allows users to type their first/given name and it will show up once the button is clicked. 
    lastname = str(document.getElementById('last_name').value)
    #This variable is also a string but targets the last_name id found in the page1.html file. 

    #All are different variables but similar functions which is to hold the data for when it is time to compute for the gwa.
    science = float(document.getElementById('science').value) 
    #A variable that allows users to input a numerical number and ensure that it is concerted into a float.

    math = float(document.getElementById('math').value)
    #A variable that allows users to input a numerical number and ensure that it is concerted into a float.

    english = float(document.getElementById('english').value)
    #A variable that allows users to input a numerical number and ensure that it is concerted into a float.

    filipino = float(document.getElementById('filipino').value)
    #A variable that allows users to input a numerical number and ensure that it is concerted into a float.

    ict = float(document.getElementById('ict').value)
    #A variable that allows users to input a numerical number and ensure that it is concerted into a float.

    pe = float(document.getElementById('pe').value)
    #A variable that allows users to input a numerical number and ensure that it is concerted into a float.

    subjects = ['Science', 'Math', 'English', 'Filipino', 'ICT', 'PE']

    #This code will start calculating the gwa through multiplication, division, and addition operations. 
    #We call variables and use integers to calculate for the gwa.  
    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units

    #This creates a multi-line string through the f-string. 
    #We also call certain elements. Example: {subjects[0]} would give us the first subject. 
    #First element is always 0 and then follows with 1,2,3, and etc.
    summary = f"""
        {subjects[0]}: {science:.0f} |
        {subjects[1]}: {math:.0f} |
        {subjects[2]}: {english:.0f} |
        {subjects[3]}: {filipino:.0f} |
        {subjects[4]}: {ict:.0f} |
        {subjects[5]}: {pe:.0f} |
    """
    #This displays the result to our target which is 'output'. 
    #we call variables above in the display so that the information gathered would be included in our display box. 
    #Examples of variables would be: firstname, lastname, gwa, and more.
    display(f'Name: {firstname} {lastname}', target='student_info')
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa:.2f}', target='output')
