# =============================================
# Backend: helpdesk_backend.py
# Frontend: helpdesk.html
# Connected via: fetch('/api/helpdesk') → POST
# =============================================
# RUN COMMAND:
#   pip install flask
#   python helpdesk_backend.py
# Then open: http://localhost:5003
# =============================================

from flask import Flask, request, jsonify, send_file
app = Flask(__name__)

@app.route('/')
def home(): return send_file('helpdesk.html')

@app.route('/api/helpdesk', methods=['POST'])
def helpdesk():
    d = request.json
    solutions = {
        "internet": ("Internet Issue", "Restart Router"),
        "software": ("Software Crash", "Reinstall Software"),
        "password": ("Password Reset", "Create New Password"),
        "printer":  ("Printer Not Working", "Check Printer Cable")
    }
    prob, sol = solutions.get(d.get('problem'), ("Unknown Problem", "Contact Technical Team"))
    return jsonify(user_name=d.get('name'), problem=prob, solution=sol, status="Resolved")

if __name__ == '__main__':
    app.run(port=5003, debug=True)

# RUN: python helpdesk_backend.py
