# =============================================
# Backend: info_backend.py
# Frontend: info.html
# Connected via: fetch('/api/info') → POST
# =============================================
# RUN COMMAND:
#   pip install flask
#   python info_backend.py
# Then open: http://localhost:5002
# =============================================

from flask import Flask, request, jsonify, send_file
app = Flask(__name__)

@app.route('/')
def home(): return send_file('info.html')

@app.route('/api/info', methods=['POST'])
def info():
    d = request.json
    t = d.get('type')
    if t == "student":
        return jsonify(category="Student", name=d.get('name'), roll_no=d.get('id'), branch=d.get('branch_dept'), status="Data Stored Successfully")
    elif t == "employee":
        return jsonify(category="Employee", name=d.get('name'), emp_id=d.get('id'), department=d.get('branch_dept'), status="Data Stored Successfully")
    return jsonify(error="Invalid Data Type"), 400

if __name__ == '__main__':
    app.run(port=5002, debug=True)

# RUN: python info_backend.py
