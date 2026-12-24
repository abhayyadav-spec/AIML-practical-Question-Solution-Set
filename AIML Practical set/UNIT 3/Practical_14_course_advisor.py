# Experiment 14: Recommend elective courses based on student interests and skills
courses = {
    "Machine Learning": {"python", "math", "ai"},
    "Web Development": {"html", "css", "javascript"},
    "Data Science": {"python", "math", "statistics"},
    "Cyber Security": {"networking", "security", "linux"}
}
interests = {"python", "ai", "math"}
scores = {}
for course, tags in courses.items():
    scores[course] = len(interests & tags)
for course, score in sorted(scores.items(),
                            key=lambda item: item[1], reverse=True):
    print(course, "->", score, "matches")
Machine Learning -> 3 matches
Data Science -> 2 matches
Web Development -> 0 matches
Cyber Security -> 0 matches
