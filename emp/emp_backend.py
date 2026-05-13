# =============================================
# Backend: emp_backend.py
# Frontend: emp.html
# Connected via: fetch('/api/employee') → POST
# =============================================
# RUN COMMAND:
#   pip install flask
#   python emp_backend.py
# Then open: http://localhost:5004
# =============================================

from flask import Flask, request, jsonify, send_file
app = Flask(__name__)

@app.route('/')
def home(): return send_file('emp.html')

@app.route('/api/employee', methods=['POST'])
def employee():
    d = request.json
    a, r, p = int(d.get('attendance', 0)), int(d.get('rating', 0)), int(d.get('projects', 0))

    if a >= 80 and r >= 8 and p >= 5:   perf, bonus = "Excellent", "Eligible"
    elif a >= 60 and r >= 5:            perf, bonus = "Good", "Not Eligible"
    else:                               perf, bonus = "Needs Improvement", "Training Required"

    return jsonify(employee_name=d.get('name'), employee_id=d.get('empid'), attendance=a, rating=r, projects=p, performance=perf, bonus=bonus, status="Evaluation Completed Successfully")

if __name__ == '__main__':
    app.run(port=5004, debug=True)

# RUN: python emp_backend.py
