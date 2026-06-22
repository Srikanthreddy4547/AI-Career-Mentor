from flask import Flask, render_template, request, jsonify, send_file
from reportlab.pdfgen import canvas
import json

app = Flask(__name__)

with open("data/careers.json", "r", encoding="utf-8") as file:
    careers = json.load(file)

@app.route('/')
def home():
    return "AI Career Mentor Project Started Successfully"

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')
@app.route('/resume')
def resume():
    return render_template('resume.html')
@app.route('/trends')
def trends():
    return render_template('trends.html')
@app.route('/download_resume')
def download_resume():

    name = request.args.get("name", "")
    email = request.args.get("email", "")
    phone = request.args.get("phone", "")
    location = request.args.get("location", "")
    linkedin = request.args.get("linkedin", "")
    summary = request.args.get("summary", "")
    languages = request.args.get("languages", "")
    libraries = request.args.get("libraries", "")
    concepts = request.args.get("concepts", "")
    tools = request.args.get("tools", "")
    internship = request.args.get("internship", "")
    degree = request.args.get("degree", "")
    cgpa = request.args.get("cgpa", "")

    internship_company = request.args.get(
        "internship_company", ""
    )

    internship_duration = request.args.get(
    "internship_duration", ""
    )
    certifications = request.args.get("certifications", "")
    achievements = request.args.get("achievements", "")
    education = request.args.get("education", "")
    skills = request.args.get("skills", "")
    projects = request.args.get("projects", "")

    pdf_file = "resume.pdf"

    c = canvas.Canvas(pdf_file)

    # Header
    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, 810, name.upper())

    c.line(50, 800, 550, 800) 
    c.setFont("Helvetica", 12)
    c.drawString(
    50,
    775,
    f"{phone} | {email}"
)

    c.drawString(
    50,
    755,
    f"{location} | {linkedin}"
)

    c.line(50, 740, 550, 740)

    c.line(50, 725, 550, 725)

# Summary
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 700, "SUMMARY")

    c.setFont("Helvetica", 12)
    c.drawString(50, 680, summary)

# Skills
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 640, "SKILLS")

    c.setFont("Helvetica", 12)
    c.drawString(50, 620, f"Languages: {languages}")
    c.drawString(50, 600, f"Libraries: {libraries}")
    c.drawString(50, 580, f"Concepts: {concepts}")
    c.drawString(50, 560, f"Tools: {tools}")

# Internship
    # Internship
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 520, "INTERNSHIP")

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, 500, internship_company)

    c.setFont("Helvetica", 12)
    c.drawString(50, 480, internship_duration)

    c.drawString(50, 460, internship)   

# Projects
    # Certifications
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 460, "CERTIFICATIONS")

    c.setFont("Helvetica", 12)
    c.drawString(50, 440, certifications)

    # Achievements
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 400, "ACHIEVEMENTS")

    c.setFont("Helvetica", 12)
    c.drawString(50, 380, achievements)

    # Projects
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 340, "PROJECTS")

    c.setFont("Helvetica", 12)
    c.drawString(50, 320, projects)

    # Education
    
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, 280, "EDUCATION")

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, 260, degree)

    c.setFont("Helvetica", 12)
    c.drawString(50, 240, f"CGPA: {cgpa}")

    c.drawString(50, 220, education)

    c.save()

    return send_file(
        pdf_file,
        as_attachment=True
    )

@app.route('/ask', methods=['POST'])
def ask():

    data = request.get_json()
    question = data['question'].lower()

    print("User Question:", question)
        # Career Recommendation Engine
    
   # Career Comparison
    if "roadmap" in question and "ai engineer" in question:

     return jsonify({
        "answer": """
        <div class='card'>

        <h2>🚀 AI Engineer Roadmap</h2>

        1️⃣ Learn Python<br><br>

        2️⃣ Learn NumPy & Pandas<br><br>

        3️⃣ Learn Machine Learning<br><br>

        4️⃣ Build ML Projects<br><br>

        5️⃣ Learn Deep Learning<br><br>

        6️⃣ Apply for AI Jobs

        </div>
        """
    }) 


    if "vs" in question:

     if "ai engineer" in question and "data analyst" in question:

        return jsonify({
            "answer": """
            <div class='card'>

            <h2>⚔️ AI Engineer vs Data Analyst</h2>

            <p><b>Salary</b></p>
            AI Engineer → 6-15 LPA<br>
            Data Analyst → 4-10 LPA<br><br>

            <p><b>Skills</b></p>
            AI Engineer → Python, ML, Deep Learning<br>
            Data Analyst → SQL, Power BI, Excel<br><br>

            <p><b>Future Scope</b></p>
            AI Engineer → Very High<br>
            Data Analyst → High

            </div>
            """
        })

    if "data engineer" in question and "data analyst" in question:

        return jsonify({
            "answer": """
            <div class='card'>

            <h2>⚔️ Data Engineer vs Data Analyst</h2>

            <p><b>Salary</b></p>
            Data Engineer → 5-12 LPA<br>
            Data Analyst → 4-10 LPA<br><br>

            <p><b>Skills</b></p>
            Data Engineer → Python, SQL, Cloud<br>
            Data Analyst → SQL, Power BI, Excel<br><br>

            <p><b>Future Scope</b></p>
            Data Engineer → Very High<br>
            Data Analyst → High

            </div>
            """
        })   
    if "projects" in question and "ai engineer" in question:

     return jsonify({
        "answer": """
        <div class='card'>

        <h2>🤖 Top AI Engineer Projects</h2>

        • Chatbot using Python<br>
        • Resume Screening AI<br>
        • Face Recognition System<br>
        • Disease Prediction System<br>
        • AI Career Mentor

        </div>
        """
    })

    if "projects" in question and "data analyst" in question:

     return jsonify({
        "answer": """
        <div class='card'>

        <h2>📊 Top Data Analyst Projects</h2>

        • Sales Dashboard<br>
        • HR Analytics Dashboard<br>
        • Customer Churn Analysis<br>
        • Blinkit Dashboard<br>
        • Supermarket Profit Analysis

        </div>
        """
    }) 

    if (
        "i like coding" in question
        or "coding" in question
        or "developer" in question
        or "software" in question
    ):

        return jsonify({
            "answer": """
            <div class='card'>

            <h2>🎯 Recommended Careers</h2>

            <h3>1️⃣ Software Developer</h3>
            <p>Build Websites, Apps and Software Systems</p>

            <h3>2️⃣ AI Engineer</h3>
            <p>Build AI and Machine Learning Solutions</p>

            <h3>3️⃣ Data Engineer</h3>
            <p>Build Data Pipelines and Cloud Systems</p>

            </div>
            """
        })

    if (
        "high salary" in question
        or "salary" in question
        or "money" in question
    ):

        return jsonify({
            "answer": """
            <div class='card'>

            <h2>💰 Highest Salary Careers</h2>

            <h3>1️⃣ AI Engineer</h3>
            <p>6-15 LPA</p>

            <h3>2️⃣ Data Engineer</h3>
            <p>5-12 LPA</p>

            <h3>3️⃣ Cybersecurity Analyst</h3>
            <p>5-10 LPA</p>

            </div>
            """
        })
        # Telugu Support

    if (
        "కోడింగ్" in question
        or "coding" in question
        or "ప్రోగ్రామింగ్" in question
    ):
        return jsonify({
            "answer": """
            <div class='card'>
            <h2>👨‍💻 Coding ఇష్టపడే వారికి</h2>

            • Software Developer<br>
            • AI Engineer<br>
            • Data Engineer<br>
            • Data Analyst<br>
            • Cybersecurity Analyst

            </div>
            """
        })

    if (
        "జీతం" in question
        or "salary" in question
        or "డబ్బు" in question
    ):
        return jsonify({
            "answer": """
            <div class='card'>
            <h2>💰 అధిక జీతం వచ్చే Careers</h2>

            • AI Engineer (6-15 LPA)<br>
            • Data Engineer (5-12 LPA)<br>
            • Cybersecurity Analyst (5-10 LPA)<br>
            • VLSI Engineer (5-12 LPA)

            </div>
            """
        })

    if (
        "భవిష్యత్తు" in question
        or "future" in question
    ):
        return jsonify({
            "answer": """
            <div class='card'>
            <h2>🚀 Future Scope ఉన్న Careers</h2>

            • AI Engineer<br>
            • Data Engineer<br>
            • Cybersecurity Analyst<br>
            • IoT Engineer<br>
            • Embedded Systems Engineer

            </div>
            """
        })

    if (
        "ece" in question
        or "ఈసీఈ" in question
        or "electronics" in question
        or "ఎలక్ట్రానిక్స్" in question
    ):
        return jsonify({
            "answer": """
            <div class='card'>
            <h2>📡 ECE Students కి Best Careers</h2>

            • Embedded Systems Engineer<br>
            • VLSI Engineer<br>
            • IoT Engineer<br>
            • Software Developer<br>
            • AI Engineer

            </div>
            """
        })

    # CSE
    if "cse" in question or "computer science" in question:
        return jsonify({
            "answer": """
            <div class='card'>
            <h2>💻 Best Careers for CSE Students</h2>
            • Software Developer<br>
            • AI Engineer<br>
            • Data Analyst<br>
            • Data Engineer<br>
            • Cybersecurity Analyst
            </div>
            """
        })

    # ECE
    if "ece" in question or "electronics" in question:
        return jsonify({
            "answer": """
            <div class='card'>
            <h2>📡 Best Careers for ECE Students</h2>
            • Embedded Systems Engineer<br>
            • VLSI Engineer<br>
            • IoT Engineer<br>
            • Software Developer<br>
            • AI Engineer
            </div>
            """
        })

    # Coding
    if "coding" in question or "programming" in question:
        return jsonify({
            "answer": """
            <div class='card'>
            <h2>👨‍💻 Careers for Students Who Like Coding</h2>
            • Software Developer<br>
            • AI Engineer<br>
            • Data Engineer<br>
            • Data Analyst<br>
            • Cybersecurity Analyst
            </div>
            """
        })

    # Salary
    if "salary" in question or "high salary" in question:
        return jsonify({
            "answer": """
            <div class='card'>
            <h2>💰 Highest Paying Careers</h2>
            • AI Engineer<br>
            • Data Engineer<br>
            • Cybersecurity Analyst<br>
            • VLSI Engineer<br>
            • Cloud Engineer
            </div>
            """
        })

    # Future
    if "future" in question:
        return jsonify({
            "answer": """
            <div class='card'>
            <h2>🚀 Careers with Strong Future Scope</h2>
            • AI Engineer<br>
            • Data Engineer<br>
            • Cybersecurity Analyst<br>
            • Embedded Systems Engineer<br>
            • IoT Engineer
            </div>
            """
        })
    

    
    for career in careers:

        if career["career"].lower() in question:

            projects_html = "<br>".join(
                [f"• {project}" for project in career["projects"]]
            )

            answer = f"""
            <div class='card'>

                <h2>🚀 {career['career']}</h2>

                <p><b>💰 Salary:</b> {career['salary']}</p>

                <div class='section' onclick="toggle('skills')">
                    ➕ Skills Required
                </div>

                <div class='content' id='skills'>
                    {'<br>'.join(career['skills'])}
                </div>

                <div class='section' onclick="toggle('roadmap')">
                    ➕ Learning Roadmap
                </div>

                <div class='content' id='roadmap'>
                    {career['roadmap']}
                </div>

                <div class='section' onclick="toggle('future')">
                    ➕ Future Scope
                </div>

                <div class='content' id='future'>
                    {career['future_scope']}
                </div>

                <div class='section' onclick="toggle('projects')">
                    ➕ Top 5 Resume Projects
                </div>

                <div class='content' id='projects'>
                    {projects_html}
                </div>

            </div>
            """

            return jsonify({"answer": answer})

    return jsonify({
        "answer": """
        <div class='card'>
        <h2>🤖 AI Career Mentor</h2>

        Try asking:

        <br><br>

        • AI Engineer<br>
        • Data Analyst<br>
        • I am a CSE student<br>
        • I am an ECE student<br>
        • I like coding<br>
        • High salary careers<br>
        • Future careers

        </div>
        """
    })

if __name__ == "__main__":
    app.run(debug=True)