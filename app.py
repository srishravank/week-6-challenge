from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        topic = request.form.get("topic")
        priority = request.form.get("priority")

        # TECH STACK COMPARISON
        if topic == "tech":
            result = {
                "title": "Tech Stack Comparison",
                "option1": "MERN Stack",
                "option2": "Django Stack",
                "opt1_pros": [
                    "Fast frontend development",
                    "Highly flexible UI"
                ],
                "opt1_cons": [
                    "SEO needs extra setup",
                    "Higher memory usage"
                ],
                "opt2_pros": [
                    "Built-in authentication",
                    "Strong security"
                ],
                "opt2_cons": [
                    "Slower UI development",
                    "Less frontend flexibility"
                ],
                "summary": (
                    "Both MERN and Django have strengths. "
                    "The best choice depends on your priorities."
                )
            }

            if priority == "fast":
                result["summary"] = (
                    "If fast development and UI flexibility are priorities, "
                    "MERN Stack is suitable. Django focuses more on backend stability."
                )
            elif priority == "scalable":
                result["summary"] = (
                    "For scalability and long-term maintainability, "
                    "Django is a better choice than MERN."
                )
            elif priority == "cost":
                result["summary"] = (
                    "For cost-sensitive projects, MERN may reduce initial overhead, "
                    "while Django benefits larger teams."
                )

        # CLOUD SERVICE COMPARISON
        elif topic == "cloud":
            result = {
                "title": "Cloud Service Comparison",
                "option1": "AWS EC2",
                "option2": "AWS Lambda",
                "opt1_pros": [
                    "Full server control",
                    "Good for long-running applications"
                ],
                "opt1_cons": [
                    "Higher maintenance",
                    "Manual scaling required"
                ],
                "opt2_pros": [
                    "No server management",
                    "Pay only for usage"
                ],
                "opt2_cons": [
                    "Execution time limits",
                    "Cold start latency"
                ],
                "summary": (
                    "Both EC2 and Lambda serve different workloads. "
                    "The choice depends on usage patterns."
                )
            }

            if priority == "fast":
                result["summary"] = (
                    "Lambda enables faster deployment without server setup, "
                    "while EC2 requires infrastructure configuration."
                )
            elif priority == "scalable":
                result["summary"] = (
                    "Lambda automatically scales with demand, "
                    "whereas EC2 requires manual or auto-scaling configuration."
                )
            elif priority == "cost":
                result["summary"] = (
                    "Lambda is cost-effective for low or unpredictable traffic, "
                    "while EC2 suits constant workloads."
                )

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
