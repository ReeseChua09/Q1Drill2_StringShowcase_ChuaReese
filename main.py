from pyscript import when, display, document

@when("click", "#submit-btn")
def show_message(event):
    name = document.querySelector("#name").value
    age = document.querySelector("#age").value
    campus = document.querySelector("#campus").value
    year_level = document.querySelector("#year_level").value
    hobbies = document.querySelector("#hobbies").value  


    # Clear the output div first
    document.querySelector("#output").innerText = ""

    # Multiline message using input values
    message = f"""𐀪𐀪 Student Profile
    Name   : {name}
    Age    : {age}
    Year Level: {year_level}
    Campus : {campus}
    My Hobbies: {hobbies}

    Bio:
        Good day! My name is {name}. I am currently {age}, a year {year_level} student from {campus}.  My hobbies include {hobbies}. I’m very excited to learn and grow this year!
    """
 
    display(message, target="output")