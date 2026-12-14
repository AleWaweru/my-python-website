from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)

CLINIC_INFO = {
    "name": "Mwiki Care Clinic",
    "tagline": "Walk-In & Scheduled Visits",
    "headline": "Trusted Family & General Care Right in Your Neighborhood.",
    "summary": (
        "Routine check-ups, childhood immunizations, and same-day consultations "
        "delivered by attentive clinicians in Mwiki."
    ),
    "hours": [
        "Mon – Fri: 8:00 AM – 6:00 PM",
        "Saturday: 8:30 AM – 2:00 PM",
        "Sunday & Holidays: Closed",
    ],
    "location": "Mwiki Road, Nairobi",
    "phone": "+254 700 000 000",
    "email": "info@mwikicareclinic.example",
}

SERVICES = [
    {
        "category": "General Medicine",
        "title": "Outpatient Consultations",
        "description": "Same-day evaluations, acute illness treatment, and chronic care follow-ups.",
    },
    {
        "category": "Family Health",
        "title": "Pediatrics & Immunizations",
        "description": "Growth checks, routine vaccines, and gentle care for children and parents.",
    },
    {
        "category": "Diagnostics",
        "title": "Point-of-Care Lab Tests",
        "description": "Quick blood sugar, infection screens, urinalysis, and wellness panels.",
    },
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        clinic=CLINIC_INFO,
        services=SERVICES,
        year=datetime.now().year,
    )


if __name__ == "__main__":
    app.run(debug=True)