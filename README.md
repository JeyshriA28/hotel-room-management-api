Hotel Room Management REST API
Project Description

This project is a simple Hotel Room Management REST API developed using Python Flask. It helps manage hotel room details and provides different API endpoints to retrieve room information.

Technologies Used
Python
Flask
REST API
JSON
Features
Display hotel welcome message.
Display all hotel rooms.
Display room details using Room ID.
Display available rooms.
Display total number of rooms.
Display rooms costing above ₹2000.
Display rooms based on room type (Single, Double, Deluxe).
Installation

Install Flask:

bash
pip install flask

How to Run
Clone the repository:
bash
git clone https://github.com/your-username/hotel-room-management-api.git

Open the project folder.
Run the Python file:
bash
python hotel.py

Open the browser:
text
http://127.0.0.1:5000/

API Endpoints
Method	Endpoint	Description
GET	/	Hotel welcome message
GET	/rooms	Display all rooms
GET	/rooms/101	Display room by ID
GET	/available	Display available rooms
GET	/rooms/count	Display total rooms
GET	/expensive	Display rooms above ₹2000
GET	/roomstype/single	Display single rooms
Sample Room Details
Room ID	Type	Price	Availability
101	Single	₹1500	Available
102	Double	₹2500	Not Available
103	Single	₹1800	Available
104	Deluxe	₹3500	Available
105	Double	₹2200	Not Available
Project Structure
text
hotel-room-management-api/
│
├── hotel.py
└── README.md

Author

Your Name

License

This project is created for educational purposes.
