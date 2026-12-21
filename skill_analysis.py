
career_skills = {
    "AI Engineer": ["Python", "Maths", "Problem Solving"],
    "Software Engineer": ["Java", "Python", "Problem Solving"],
    "Data Scientist": ["Python", "SQL", "Maths"],
    "Data Analyst": ["SQL", "Python", "Maths"],
    "Cybersecurity Analyst": ["Python", "Problem Solving"],
    "Cloud Engineer": ["Java", "Python", "Problem Solving"]
}

def analyze_skill_gap(career, student_skills):
    required = career_skills.get(career, [])
    missing = []

    for skill in required:
        if student_skills.get(skill, 0) < 60:
            missing.append(skill)

    return missing
