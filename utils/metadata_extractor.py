import re

def extract_metadata(text):

    metadata = {}

    # Name → first line assumption
    lines = text.strip().split("\n")
    metadata["candidate_name"] = lines[0].strip()

    # Skills detection
    skills_list = [
        "Python","Java","Machine Learning","Deep Learning",
        "SQL","Spring","React","Node","AWS","Docker"
    ]

    found_skills = []
    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    if found_skills:
        metadata["skills"] = ", ".join(found_skills)
    else:
        metadata["skills"] = "None"

    # Experience detection
    exp_match = re.search(r'(\d+)\+?\s*years', text.lower())
    if exp_match:
        metadata["experience_years"] = int(exp_match.group(1))
    else:
        metadata["experience_years"] = 0

    # Education detection
    if "mca" in text.lower():
        metadata["education"] = "MCA"
    elif "b.tech" in text.lower():
        metadata["education"] = "B.Tech"
    else:
        metadata["education"] = "Unknown"

    return metadata