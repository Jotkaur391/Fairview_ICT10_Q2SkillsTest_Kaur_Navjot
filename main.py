from pyscript import document

# ================= Club Information Dictionary =================
clubs = {
    "Marching Band": {
        "Description": "None",
        "Meeting Time": "Tuesday and Wednesday, 3:00 PM – 4:30 PM",
        "Location": "Band Room",
        "Moderator": "Mr. Emilio Alumno",
        "Members": 25
    },
    "Science Club": {
        "Description": "None",
        "Meeting Time": "Tuesday, 03:00 PM – 04:00 PM",
        "Location": "Room 404",
        "Moderator": "Ms. Jameelyn Maramag",
        "Members": 30
    },
    "Glee Club": {
        "Description": "None",
        "Meeting Time": "Monday, 3:00 PM – 5:00 PM",
        "Location": "High School Music Room",
        "Moderator": "Mr. Denver Martin",
        "Members": 20
    },
    "Communications Arts Club": {
        "Description": "None",
        "Meeting Time": "Wednesday, 03:00 PM – 04:00 PM",
        "Location": "Auditorium",
        "Moderator": "Ms. Yannis Fernandez",
        "Members": 18
    },
    "Volleyball Varsity": {
        "Description": "None",
        "Meeting Time": "Wednesday, 03:00 PM – 04:00 PM",
        "Location": "Quadrangle",
        "Moderator": "Mr. Adrian Ruiz",
        "Members": 40
    },
    "Social Sience Club": {
        "Description": "None",
        "Meeting Time": "Tuesday, 03:00 PM – 04:00 PM",
        "Location": "Room 409",
        "Moderator": "None",
        "Members": 40
    },
    "COCC": {
        "Description": "None",
        "Meeting Time": "Wednesday, 02:30 PM – 04:30 PM",
        "Location": "Quadrangle/ Teatro Preciosa",
        "Moderator": "SSgt. Jemima David PA (Res)",
        "Members": 40
    },
    "Dance Club": {
        "Description": "None",
        "Meeting Time": "Tuesday, 3:00 PM – 5:00 PM",
        "Location": "Teatro Preciosa",
        "Moderator": "Mr. Alfred Cases ",
        "Members": 40
    },
    "Math Club": {
        "Description": "None",
        "Meeting Time": "Monday, 02:30 PM – 3:00 PM",
        "Location": "Room 404",
        "Moderator": "Mr. Nicole Gabuya",
        "Members": 40
    },
    "Basketball Varsity": {
        "Description": "None",
        "Meeting Time": "Monday, 03:00 PM – 04:00 PM",
        "Location": "Quadrangle",
        "Moderator": "Mr. Adrian Ruiz",
        "Members": 40
    }                                                                                                                                                          
}

# ================= Display Club Info =================
def show_club_info(event):
    selected = document.getElementById("clubDropdown").value

    if not selected:
        document.getElementById("summary").innerText = "Please select a club first!"
        return

    info = clubs[selected]

    summary_text = f"""
🏫 CLUB INFORMATION

📌 Name: {selected}

📝 Description:
{info['Description']}

⏰ Meeting Time:
{info['Meeting Time']}

📍 Location:
{info['Location']}

👨‍🏫 Moderator:
{info['Moderator']}

👥 Number of Members:
{info['Members']}
"""

    document.getElementById("summary").innerText = summary_text


def show_home(event):
    document.getElementById("home-section").style.display = "block"