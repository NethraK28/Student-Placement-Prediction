from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Keep these two .pkl files in the same folder as app.py
with open("prediction-svc-model.pkl", "rb") as file:
    model = pickle.load(file)

with open("prediction-lb.pkl", "rb") as file:
    lb_branch = pickle.load(file)

BRANCHES = [str(branch) for branch in lb_branch.classes_]

def predict_placement(
    branch="CE",
    college_tier="Tier-2",
    cgpa=6.48,
    backlogs=0,
    coding_skills=5.2,
    dsa_score=3.1,
    aptitude_score=48.4,
    communication_skills=5.0,
    ml_knowledge=1.1,
    system_design=6.7,
    internships=1,
    projects_count=4,
    certifications=3,
    hackathons=0,
    extracurriculars=0
):
    # Keep this feature order exactly the same as the order used during model training.
    lst = list(lb_branch.transform([branch]))

    tier_mapping = {"Tier-1": 0, "Tier-2": 1, "Tier-3": 2}
    if college_tier not in tier_mapping:
        raise ValueError("Please select a valid college tier.")

    lst = lst + [tier_mapping[college_tier]]
    lst = lst + [
        float(cgpa),
        int(backlogs),
        float(coding_skills),
        float(dsa_score),
        float(aptitude_score),
        float(communication_skills),
        float(ml_knowledge),
        float(system_design),
        int(internships),
        int(projects_count),
        int(certifications),
        int(hackathons),
        int(extracurriculars)
    ]

    result = model.predict([lst])
    prediction = int(result[0])

    if prediction == 1:
        return "Student will be placed", True
    else:
        return "Student may need more preparation", False


@app.route("/")
def home():
    return render_template("index.html", active="home")


@app.route("/about")
def about():
    return render_template("about.html", active="about")


@app.route("/methodology")
def methodology():
    return render_template("methodology.html", active="methodology")


@app.route("/predict", methods=["GET", "POST"])
def predict():
    prediction = None
    is_placed = None
    error = None
    form_data = {}

    if request.method == "POST":
        try:
            form_data = request.form.to_dict()

            branch = request.form["branch"]
            college_tier = request.form["college_tier"]

            # Numeric inputs are converted before being passed to the model.
            values = {
                "cgpa": float(request.form["cgpa"]),
                "backlogs": int(request.form["backlogs"]),
                "coding_skills": float(request.form["coding_skills"]),
                "dsa_score": float(request.form["dsa_score"]),
                "aptitude_score": float(request.form["aptitude_score"]),
                "communication_skills": float(request.form["communication_skills"]),
                "ml_knowledge": float(request.form["ml_knowledge"]),
                "system_design": float(request.form["system_design"]),
                "internships": int(request.form["internships"]),
                "projects_count": int(request.form["projects_count"]),
                "certifications": int(request.form["certifications"]),
                "hackathons": int(request.form["hackathons"]),
                "extracurriculars": int(request.form["extracurriculars"])
            }

            if branch not in BRANCHES:
                raise ValueError("Please select a valid branch.")
            if not 0 <= values["cgpa"] <= 10:
                raise ValueError("CGPA must be between 0 and 10.")
            if values["backlogs"] < 0 or values["internships"] < 0:
                raise ValueError("Counts cannot be negative.")

            prediction, is_placed = predict_placement(
                branch=branch,
                college_tier=college_tier,
                **values
            )
        except ValueError as exc:
            error = str(exc) or "Please enter valid values in all fields."
        except Exception as exc:
            error = "Prediction could not be completed. Check that the model files and input feature order are correct."
            print("Prediction error:", exc)

    return render_template(
        "predict.html",
        active="predict",
        branches=BRANCHES,
        prediction=prediction,
        is_placed=is_placed,
        error=error,
        form_data=form_data
    )


@app.route("/contact", methods=["GET", "POST"])
def contact():
    sent = False
    submitted_name = ""
    form_data = {}

    if request.method == "POST":
        form_data = request.form.to_dict()
        submitted_name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if submitted_name and email and message:
            # Demo only: no email is sent and no message is stored.
            sent = True
            form_data = {}

    return render_template(
        "contact.html", active="contact", sent=sent,
        submitted_name=submitted_name, form_data=form_data
    )


if __name__ == "__main__":
    # Port 5001 keeps this app separate from your insurance project on port 5000.
    app.run(host="127.0.0.1", port=5001, debug=True)
