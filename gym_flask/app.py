from flask import Flask, render_template

app = Flask(__name__)

GYM_NAME = "Steelhouse Gym"


# ---------- Home page ----------
@app.route('/')
def home():
    highlights = [
        {"title": "Strength floor", "text": "Free weights, squat racks and machines for every muscle group."},
        {"title": "Cardio zone", "text": "Treadmills, bikes and rowers with plenty of space to move."},
        {"title": "Group classes", "text": "Yoga, spin, HIIT and Zumba every day with certified instructors."},
        {"title": "Personal training", "text": "One-to-one coaching built around your goal and schedule."},
    ]
    hours = [
        ("Monday to Friday", "6:00 am to 11:00 pm"),
        ("Saturday", "7:00 am to 9:00 pm"),
        ("Sunday", "8:00 am to 6:00 pm"),
    ]
    return render_template('index.html', gym_name=GYM_NAME,
                           highlights=highlights, hours=hours)


# ---------- About Us page ----------
@app.route('/about')
def about():
    mission = ("Our mission is to make training safe, simple and enjoyable for everyone, "
               "from first-time members to experienced athletes.")
    facilities = [
        {"title": "Weights and machines", "text": "Racks, dumbbells up to 50 kg, cable stations and guided machines."},
        {"title": "Studio room", "text": "A mirrored room for yoga, HIIT and dance classes."},
        {"title": "Lockers and showers", "text": "Private lockers, hot showers and changing areas."},
        {"title": "Juice bar", "text": "Protein shakes, smoothies and healthy snacks."},
    ]
    trainers = [
        {"name": "Ali Raza", "role": "Head coach", "info": "Strength and conditioning, 10 years of experience."},
        {"name": "Sana Khan", "role": "Group class instructor", "info": "Yoga, Zumba and mobility classes."},
        {"name": "Bilal Ahmed", "role": "Personal trainer", "info": "Weight loss, muscle gain and beginner programs."},
    ]
    return render_template('about.html', gym_name=GYM_NAME, mission=mission,
                           facilities=facilities, trainers=trainers)


# ---------- Membership page ----------
@app.route('/membership')
def membership():
    plans = [
        {"name": "Basic", "price": 5000, "featured": False,
         "features": ["Full access to the gym floor", "Cardio and strength equipment", "Locker room access"],
         "missing": ["Group classes", "Personal training"]},
        {"name": "Standard", "price": 8000, "featured": True,
         "features": ["Everything in Basic", "Unlimited group classes", "Monthly body check"],
         "missing": ["Personal training"]},
        {"name": "Premium", "price": 12000, "featured": False,
         "features": ["Everything in Standard", "8 personal training sessions",
                      "Custom workout and diet plan", "Guest pass every month"],
         "missing": []},
    ]
    services = [
        {"title": "Group classes", "text": "Yoga, spin, HIIT and Zumba, 40+ classes every week."},
        {"title": "Personal training", "text": "One-to-one sessions with a certified trainer."},
        {"title": "Diet planning", "text": "Meal plans that match your training goal."},
        {"title": "Body check", "text": "Monthly weight, body fat and progress review."},
    ]
    return render_template('membership.html', gym_name=GYM_NAME,
                           plans=plans, services=services)


if __name__ == '__main__':
    app.run(debug=True)
