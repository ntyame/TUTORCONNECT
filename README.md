# TutorConnect — Project README
## 1. Project overview
TutorConnect is a Flask web application for connecting learners with tutors.
The platform is designed for students, parents, tutors, and administrators.
It helps learners discover tutors by subject, level, location, price, and rating.
It also provides booking, availability, messaging, reviews, and moderation.
The project is intended for local development and academic demonstration.
The application uses Python and Flask for the backend.
The frontend uses HTML, CSS, JavaScript, and Jinja templates.
SQLite is available as the default local database.
MySQL is supported for a production-style database setup.
The application can run without a preloaded database file.
The local SQLite database is created automatically when the app starts.
## 2. Problem statement
Finding a suitable private tutor can be difficult for many learners.
Students often depend on informal recommendations or social media posts.
Those methods do not provide a consistent tutor discovery experience.
Important information such as subject, level, price, and availability can be scattered.
Parents may also need a simple way to identify suitable tutors.
Tutors need a central place where learners can discover their services.
Administrators need basic tools to review tutor profiles and bookings.
TutorConnect brings these activities into one web platform.
## 3. Main objectives
Provide a clear tutor discovery interface.
Allow students to create accounts securely.
Allow parents to create accounts securely.
Allow tutors to create professional profiles.
Allow administrators to moderate tutor profiles.
Support tutor search by multiple useful filters.
Support booking requests for tutoring sessions.
Support tutor availability management.
Support communication between learners and tutors.
Support reviews after completed sessions.
Support dispute reporting and administrative resolution.
Provide a responsive and simple user interface.
## 4. Key features
Responsive landing and welcome pages.
Student registration and login.
Parent registration and login.
Tutor registration and login.
Administrator login and dashboard.
Password hashing with Werkzeug security utilities.
Session-based authentication.
Tutor directory with search filters.
Subject filtering.
Academic level filtering.
Location filtering.
Maximum price filtering.
Minimum rating filtering.
Verified tutor visibility.
Tutor profile information.
Tutor language information.
Tutor availability information.
Tutor response information.
WhatsApp contact link generation.
Booking request creation.
Booking status management.
Availability slot creation.
Private messaging between signed-in users and tutors.
Reviews from students after completed bookings.
Average tutor rating calculation.
Dispute submission.
Admin dispute resolution.
Admin user banning.
Admin tutor approval and rejection.
Basic dashboard statistics.
Demo tutor records for local testing.
## 5. Verification change
The project no longer asks tutors for a diploma or certificate.
The certificate field has been removed from the application database.
The certificate field has been removed from the MySQL schema.
Certificate-related wording has been removed from the administrator dashboard.
Certificate-related wording has been removed from project documentation.
Tutor verification can still use the remaining identity and account checks.
The tutor registration flow is therefore shorter and easier to complete.
No certificate upload is required by the current version.
## 6. Technology stack
Python 3.10 or newer is recommended.
Flask 3 is used as the web framework.
Jinja2 is used for server-side HTML rendering through Flask.
SQLite provides a lightweight local database.
MySQL is supported through mysql-connector-python.
HTML5 provides the page structure.
CSS3 provides the visual design.
JavaScript provides client-side interactions.
Werkzeug provides password hashing and secure filename handling.
## 7. Clean project structure
```text
TutorConnect/
├── app.py
├── schema.sql
├── requirements.txt
├── README.md
├── statistic/
│   ├── app.js
│   ├── style.css
│   ├── theme.css
│   └── welcome.css
└── template/
    ├── admin.html
    ├── admin_login.html
    ├── availability.html
    ├── book.html
    ├── index.html
    ├── login.html
    ├── messages.html
    ├── register_lecturer.html
    ├── register_parent.html
    ├── register_student.html
    ├── resources.html
    ├── review.html
    ├── tutors.html
    └── welcome.html
```
## 8. Removed unnecessary project artifacts
The old nested project ZIP has been removed.
The Python __pycache__ directory has been removed.
The compiled Python bytecode file has been removed.
The bundled SQLite database file has been removed.
The project is distributed as source code instead of generated runtime artifacts.
A fresh database is created automatically when SQLite mode is used.
This keeps the archive smaller and easier to understand.
## 9. Installation
Open a terminal in the TutorConnect directory.
Create a Python virtual environment.
Use `python -m venv .venv` on Windows or Linux.
Activate the virtual environment before installing packages.
On Windows PowerShell use `.venv\Scripts\Activate.ps1`.
On Windows Command Prompt use `.venv\Scripts\activate`.
On Linux or macOS use `source .venv/bin/activate`.
Install dependencies with `pip install -r requirements.txt`.
## 10. Run with SQLite
SQLite is the simplest way to test the project.
No MySQL server is required for the basic local mode.
Run the application with `python app.py`.
Flask starts the development server on port 5000.
Open `http://127.0.0.1:5000` in a browser.
The local database file is generated automatically.
The default database location is beside `app.py`.
The location can be changed with the `LOCAL_DATABASE` environment variable.
## 11. Windows example
Open PowerShell in the project directory.
Create the environment with `python -m venv .venv`.
Activate it with `.venv\Scripts\Activate.ps1`.
Install packages with `pip install -r requirements.txt`.
Start the server with `python app.py`.
Visit `http://127.0.0.1:5000`.
Stop the development server with Ctrl+C.
## 12. MySQL setup
MySQL mode is optional for local testing.
Install and start MySQL or MariaDB before using MySQL mode.
XAMPP can be used to provide a local MySQL or MariaDB server.
Create the database using the included `schema.sql` file.
The schema creates the `tutorconnect` database.
The schema creates users, tutors, bookings, availability, reviews, messages, and disputes.
Configure the database connection through environment variables.
## 13. MySQL environment variables
Set `MYSQL_HOST` to the database server address.
Set `MYSQL_USER` to the database username.
Set `MYSQL_PASSWORD` to the database password.
Set `MYSQL_DATABASE` to `tutorconnect`.
Set `SECRET_KEY` to a strong secret in real deployments.
Example host value: `127.0.0.1`.
Example local XAMPP username: `root`.
Never expose a production database password in source code.
## 14. Database schema
The `users` table stores account information.
The `tutors` table stores tutor profiles.
The `bookings` table stores session requests.
The `availability` table stores tutor time slots.
The `reviews` table stores learner feedback.
The `messages` table stores user-to-tutor messages.
The `disputes` table stores reported booking problems.
Foreign keys connect bookings and availability to tutors.
Review ratings are constrained to values from one to five.
## 15. Authentication
Passwords are never stored as plain text.
Werkzeug generates a password hash during registration.
The login process verifies passwords against their stored hash.
User sessions store the signed-in user's basic identity.
Admin pages require the administrator role.
Tutor availability pages require the lecturer role.
Users can log out and clear their current session.
## 16. Tutor registration
A tutor provides a name and email address.
A tutor provides a password.
A tutor provides a phone or WhatsApp number.
A tutor selects a subject.
A tutor provides an education level.
A tutor provides a city or neighbourhood.
A tutor provides availability information.
A tutor can select a preferred language.
The tutor profile starts as unverified.
An administrator can approve or reject the profile.
No diploma or certificate upload is part of this workflow.
## 17. Student registration
A student provides a name.
A student provides a unique email address.
A student chooses a password.
The password is hashed before storage.
The student can then log in.
Students can browse verified tutors.
Students can create booking requests.
Students can communicate with tutors.
Students can review completed sessions.
## 18. Parent registration
Parents have a dedicated registration route.
Parent accounts use the same secure password hashing mechanism.
Parents can log in through the normal login page.
The parent role is stored in the users table.
Additional parent-specific features can be added later.
## 19. Tutor discovery
The `/tutors` page displays verified tutors.
Users can search by subject.
Users can filter by academic level.
Users can filter by location.
Users can set a maximum hourly price.
Users can filter by minimum rating.
Results are ordered by rating and review count.
Unverified tutor profiles are excluded from normal discovery.
## 20. Booking workflow
A learner opens a tutor booking page.
The learner selects a future date.
The learner can provide a start time when available.
The learner provides contact information.
The learner can add a note to the request.
The request starts with a pending status.
An administrator can confirm or decline the booking.
A completed booking can receive a review.
## 21. Availability workflow
A signed-in tutor can open the availability page.
The tutor selects a date.
The tutor enters a start time.
The tutor enters an end time.
The slot is stored in the availability table.
Available future slots can be displayed during booking.
## 22. Reviews
Only signed-in users can submit reviews.
A review is linked to a completed booking.
The rating must be between one and five.
The tutor's average rating is recalculated after a review.
The review count is also recalculated.
This creates a simple reputation mechanism.
## 23. Messaging
Signed-in users can open a tutor message page.
Messages are stored in the messages table.
The sender and recipient emails identify the conversation.
Messages are ordered by creation time.
The feature is intentionally simple for the current project scope.
A production release should add stronger authorization rules.
