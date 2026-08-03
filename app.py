import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import openai

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)

# Career suggestion logic
def get_career_recommendations(interest, skills, education, work_pref):
    recommendations = []
    resources = []
    jobs = []
    upskill_links = [
        {"name": "Skill India", "link": "https://skillindia.gov.in"},
        {"name": "NSDC", "link": "https://nsdcindia.org"},
        {"name": "SWAYAM", "link": "https://swayam.gov.in"}
    ]

    if "technology" in interest.lower():
        recommendations.append("Software Developer / Coder")
        resources.extend([
            {"name": "Python for Everybody (Coursera)", "link": "https://www.coursera.org/specializations/python"},
            {"name": "FreeCodeCamp YouTube", "link": "https://www.youtube.com/c/Freecodecamp"}
        ])
    if "arts" in interest.lower() or "design" in skills.lower():
        recommendations.append("Graphic Designer / UI-UX Designer")
        resources.extend([
            {"name": "Graphic Design Specialization (Coursera)", "link": "https://www.coursera.org/specializations/graphic-design"},
            {"name": "The Futur (YouTube)", "link": "https://www.youtube.com/c/thefuturishere"}
        ])
    if "science" in interest.lower():
        recommendations.append("Medical Professional / Researcher")
        resources.extend([
            {"name": "Intro to Medical Neuroscience (Coursera)", "link": "https://www.coursera.org/learn/medical-neuroscience"}
        ])
    if "people" in interest.lower():
        recommendations.append("Teacher / HR Specialist / Counselor")
        resources.extend([
            {"name": "Teach English Online (Coursera)", "link": "https://www.coursera.org/learn/teach-english-online"}
        ])

    if "freelance" in work_pref.lower():
        jobs.extend(["https://www.fiverr.com", "https://www.upwork.com", "https://www.freelancer.com"])
    if "government" in work_pref.lower():
        jobs.extend(["https://www.sarkariresult.com", "https://www.ncs.gov.in/"])
    if "online" in work_pref.lower():
        jobs.extend(["https://weworkremotely.com", "https://remoteok.io"])

    return recommendations, resources, jobs, upskill_links

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    interest = data.get("interest", "")
    skills = data.get("skills", "")
    education = data.get("education", "")
    work_pref = data.get("work_pref", "")

    recommendations, resources, jobs, upskill_links = get_career_recommendations(
        interest, skills, education, work_pref
    )

    return jsonify({
        "careers": recommendations,
        "resources": resources,
        "jobs": jobs,
        "upskill": upskill_links
    })

if __name__ == "__main__":
    app.run(debug=True)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
