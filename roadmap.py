
roadmaps = {
    "AI Engineer": [
        "Python Programming",
        "Mathematics for AI",
        "Machine Learning",
        "Deep Learning",
        "Generative AI",
        "Build AI Projects"
    ],
    "Software Engineer": [
        "Python or Java",
        "Data Structures and Algorithms",
        "Object-Oriented Programming",
        "Database Management",
        "Web Development",
        "Build Software Projects"
    ],
    "Data Scientist": [
        "Python",
        "Statistics",
        "SQL",
        "Pandas and NumPy",
        "Machine Learning",
        "Data Visualization"
    ],
    "Data Analyst": [
        "Excel",
        "SQL",
        "Python",
        "Statistics",
        "Power BI",
        "Data Visualization"
    ],
    "Cybersecurity Analyst": [
        "Computer Networks",
        "Linux",
        "Python",
        "Cybersecurity Fundamentals",
        "Ethical Hacking Basics",
        "Security Projects"
    ],
    "Cloud Engineer": [
        "Computer Networks",
        "Linux",
        "Python",
        "Cloud Computing",
        "AWS or Azure",
        "Cloud Projects"
    ]
}

def get_roadmap(career):
    return roadmaps.get(career, ["Learn programming basics", "Build projects"])
