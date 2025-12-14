from js import document

selectedclub = { # The selectedclub dictionary stores all club information.
    "Boys_Basketball_Varsity": {
        "Name": "Boys Basketball Varsity",
        "Description": "A club where boys can train and challenge others in basketball for their development",
        "Moderator": "Mr. Adrian Ruiz",
        "Meeting Dates": "Every Monday 3:00 PM to 5:00 PM",
        "Location": "Quadrangle",
        "No. of Members": "17",
        "Category": "Non-academic",
    },
    "Girls_Volleyball_Varsity": {
        "Name": "Girls Volleyball Varsity",
        "Description": "A club where girls can train and challenge others in volleyball for their development",
        "Moderator": "Mr. Ruiz",
        "Meeting Dates": "Every Wednesday 3:00 PM to 5:00 PM",
        "Location": "The Quadrangle",
        "No. of Members": "23",
        "Category": "Non-academic",
    },
    "Math_Club": {
        "Name": "Math Club",
        "Description": "The Math Club engages in problem-solving activities and math competitions.",
        "Moderator": "Mr. Nichol Gabuya",
        "Meeting Dates": "Every Monday 2:30 PM to 4:30 PM",
        "Location": "Room 404",
        "No. of Members": "16",
        "Category": "Academic",
    },
    "Science_Club": {
        "Name": "Science Club",
        "Description": "The science club helps students with critical thinking by exposing them to laboratory activities",
        "Moderator": "Ms. Jameelyn Maramag",
        "Meeting Dates": "Every Tuesday 3:00 PM to 4:00 PM and every Friday 2:00 PM to 3:00 PM",
        "Location": "Room 404",
        "No. of Members": "18",
        "Category": "Academic",
    },
    "Marching_Band": {
        "Name": "Marching Band",
        "Description": "This club places students in a marching band, helping with skills concerning instruments",
        "Moderator": "Mr. Emilio Alumno",
        "Meeting Dates": "Every Monday, Tuesday, and Wednesday 3:00 PM to 4:30 PM",
        "Location": "Marching Band Room",
        "No. of Members": "42",
        "Category": "Non-academic",
    },
    "Glee_Club": {
        "Name": "Glee Club",
        "Description": "A club where students use their voices to sing for events on campus",
        "Moderator": "Mr. Denver Martin",
        "Meeting Dates": "Every Wednesday 3:00 PM to 5:00 PM",
        "Location": "Highschool Music Room",
        "No. of Members": "28",
        "Category": "Non-academic",
    },
}

def generate_club_information(e):
    club_value = document.getElementById("select_club").value
    info = selectedclub.get(club_value)
    target = document.getElementById("information_here")

    if not club_value or info is None:
        target.innerText = "Please select a club from the dropdown." # If no club is selected, or if the key doesn't exist in the dictionary, show a message reminding the user to choose a club.
        return

    lines = [f"{k}: {v}" for k, v in info.items()] # Each key matches the value of an option in the HTML <select> element.
    target.innerText = "\n".join(lines) # Display the final output inside the target HTML element.