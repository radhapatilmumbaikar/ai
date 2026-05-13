# =============================================
# Backend: hospital_backend.py
# Frontend: hospital.html
# Connected via: fetch('/api/hospital') → POST
# =============================================
# RUN COMMAND:
#   pip install flask
#   python hospital_backend.py
# Then open: http://localhost:5001
# =============================================

from flask import Flask, request, jsonify, send_file
app = Flask(__name__)

@app.route('/')
def home(): return send_file('hospital.html')

@app.route('/api/hospital', methods=['POST'])
def hospital():
    d = request.json
    f, c, cl, h, b, br, s = d.get('fever'), d.get('cough'), d.get('cold'), d.get('headache'), d.get('bodypain'), d.get('breathing'), d.get('stomach')

    if f and c and b:       disease, med, adv = "Flu", "Paracetamol", "Drink warm water and take rest"
    elif f and h:           disease, med, adv = "Viral Fever", "Crocin", "Take proper sleep and fluids"
    elif cl and c:          disease, med, adv = "Common Cold", "Cold Syrup", "Avoid cold drinks"
    elif br:                disease, med, adv = "Asthma", "Inhaler", "Consult Lung Specialist"
    elif s:                 disease, med, adv = "Gastric Problem", "Antacid", "Avoid oily food"
    else:                   disease, med, adv = "Healthy", "None", "Maintain healthy lifestyle"

    return jsonify(patient_name=d.get('name'), age=d.get('age'), disease=disease, medicine=med, advice=adv, doctor="Dr. Sharma", timing="9 AM to 8 PM")

if __name__ == '__main__':
    app.run(port=5001, debug=True)

# RUN: python hospital_backend.py
