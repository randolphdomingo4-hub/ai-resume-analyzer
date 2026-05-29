def analyze_resume(resume, job_description):
    resume_lower = resume.lower()
    job_lower = job_description.lower()

    skills = [
        "python",
        "excel",
        "sql",
        "automation",
        "data analysis",
        "root cause analysis",
        "process improvement",
        "quality",
        "documentation",
        "troubleshooting",
        "manufacturing",
        "engineering"
    ]

    matched_skills = []
    missing_skills = []

    for skill in skills:
        if skill in job_lower:
            if skill in resume_lower:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

    total_required = len(matched_skills) + len(missing_skills)

    if total_required > 0:
        match_score = int((len(matched_skills) / total_required) * 100)
    else:
        match_score = 0

    return match_score, matched_skills, missing_skills


def generate_suggestions(missing_skills):
    suggestions = []

    for skill in missing_skills:
        suggestions.append(f"Add a resume bullet showing experience with {skill}.")

    return suggestions


resume = "I have experience in manufacturing, troubleshooting, documentation, root cause analysis, and process improvement."

job_description = "We need an engineer with manufacturing experience, troubleshooting skills, documentation, process improvement, quality, automation, and data analysis."

score, matched, missing = analyze_resume(resume, job_description)
suggestions = generate_suggestions(missing)

print("\n--- AI Resume Analyzer Report ---")
print(f"Match Score: {score}%")
print(f"Matched Skills: {matched}")
print(f"Missing Skills: {missing}")

print("\nSuggestions:")
if suggestions:
    for suggestion in suggestions:
        print(f"- {suggestion}")
else:
    print("- Resume already matches the required skills well.")

print("\nImproved Bullet Point Example:")
if missing:
    missing_text = ", ".join(missing)
    print(f"- Supported engineering operations by developing experience related to {missing_text}, improving alignment with job requirements.")
else:
    print("- Improved production performance through troubleshooting, documentation, and process improvement activities.")