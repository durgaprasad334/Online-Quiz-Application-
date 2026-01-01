from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {
        "q": "What does CPU stand for?",
        "options": ["Central Processing Unit", "Computer Power Unit", "Core Processing Unit", "Central Program Unit"],
        "answer": "Central Processing Unit"
    },
    {
        "q": "Which language is used for web apps?",
        "options": ["Python", "Java", "HTML", "All of the above"],
        "answer": "All of the above"
    },
    {
        "q": "What is RAM?",
        "options": ["Permanent memory", "Temporary memory", "Hard disk", "CPU"],
        "answer": "Temporary memory"
    },
    {
        "q": "Which is an operating system?",
        "options": ["Linux", "Python", "Oracle", "HTML"],
        "answer": "Linux"
    },
    {
        "q": "What does HTML stand for?",
        "options": [
            "Hyper Text Markup Language",
            "High Text Machine Language",
            "Hyper Tool Markup Language",
            "None"
        ],
        "answer": "Hyper Text Markup Language"
    },
    {
        "q": "Which device is used to input data?",
        "options": ["Monitor", "Keyboard", "Printer", "Speaker"],
        "answer": "Keyboard"
    },
    {
        "q": "What is the brain of computer?",
        "options": ["RAM", "Hard Disk", "CPU", "Motherboard"],
        "answer": "CPU"
    },
    {
        "q": "Which is not a programming language?",
        "options": ["Python", "Java", "HTML", "Windows"],
        "answer": "Windows"
    },
    {
        "q": "What does OS mean?",
        "options": ["Open Software", "Operating System", "Order System", "Optical Software"],
        "answer": "Operating System"
    },
    {
        "q": "Which stores data permanently?",
        "options": ["RAM", "Cache", "Hard Disk", "Register"],
        "answer": "Hard Disk"
    },
    {
        "q": "Which is a browser?",
        "options": ["Chrome", "Linux", "Windows", "Python"],
        "answer": "Chrome"
    },
    {
        "q": "What is Python?",
        "options": ["Snake", "Programming Language", "Browser", "OS"],
        "answer": "Programming Language"
    },
    {
        "q": "What is malware?",
        "options": ["Good software", "Malicious software", "Hardware", "Browser"],
        "answer": "Malicious software"
    },
    {
        "q": "Which is a cyber attack?",
        "options": ["Phishing", "Printing", "Typing", "Scanning"],
        "answer": "Phishing"
    },
    {
        "q": "What does IP stand for?",
        "options": ["Internet Protocol", "Internal Program", "Input Process", "None"],
        "answer": "Internet Protocol"
    },
    {
        "q": "Firewall is used for?",
        "options": ["Security", "Storage", "Display", "Typing"],
        "answer": "Security"
    },
    {
        "q": "Which is an input device?",
        "options": ["Mouse", "Monitor", "Speaker", "Printer"],
        "answer": "Mouse"
    },
    {
        "q": "What is phishing?",
        "options": ["Fishing", "Cyber fraud", "Game", "OS"],
        "answer": "Cyber fraud"
    },
    {
        "q": "Which OS is open-source?",
        "options": ["Windows", "Linux", "MacOS", "DOS"],
        "answer": "Linux"
    },
    {
        "q": "What is cloud computing?",
        "options": ["Internet storage", "Local disk", "CPU process", "Printer"],
        "answer": "Internet storage"
    }
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        score = 0
        user_answers = []
        for i, q in enumerate(questions):
            selected = request.form.get(f"q{i}")
            correct = q["answer"]
            if selected == correct:
                score += 1
            user_answers.append({
                "question": q["q"],
                "selected": selected,
                "correct": correct
            })
        percentage = (score / len(questions)) * 100
        return render_template("result.html",
                               score=score,
                               total=len(questions),
                               percentage=percentage,
                               answers=user_answers)

    return render_template("quiz.html", questions=questions)

if __name__ == "__main__":
    app.run(debug=True)