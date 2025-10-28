from django.shortcuts import render

# Create your views here.

def resume_view(request):
    # Resume data dictionary for Python Developer (Entri Elevator)
    resume = {
        'name': 'Archana A S Nair',
        'age': 26,
        'gender': 'female',
        'email': 'archanaatl67@gmail.com',
        'phone': '+91-XXXXXXXXXX',

        'summary': (
            "Motivated Python Developer trained under the Entri Elevator program. "
            "Skilled in developing and maintaining web applications using Django. "
            "Strong foundation in Python, MySQL, and SQLite with interest in backend logic "
            "and database management. Eager to contribute to projects and grow as a full-stack developer."
        ),

        'skills': [
            'Python (Core & Advanced)',
            'Django Framework (Basics)',
            'HTML, CSS, Bootstrap',
            'MySQL and SQLite',
            'Git and GitHub',
            'REST API (Basics)',
            'VS Code & PyCharm',
            'Problem Solving and Debugging'
        ],

        'education': {
            'degree': 'B.Tech in Applied Electronics and Instrumentation',
            'college': 'University of Kerala',
            'year': 2020,
            'percentage': '60%'
        },

        'projects': [
            {
                'title': 'Static Resume Web Application using Django',
                'description': (
                    "Developed a Django-based web application that dynamically renders "
                    "a resume using Python dictionaries and Django templates."
                ),
                'technologies': ['Python', 'Django', 'HTML', 'CSS', 'SQLite']
            },
            {
                'title': 'Student Management System (Mini Project)',
                'description': (
                    "Created a small web app for managing student records such as registration, "
                    "attendance, and marks using Django ORM."
                ),
                'technologies': ['Django', 'MySQL', 'HTML', 'CSS']
            }
        ]
    }

    return render(request, 'resume_app/resume.html', {'resume': resume})
