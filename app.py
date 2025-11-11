from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    credit_score = int(request.form['credit_score'])
    income = int(request.form['income'])
    loan_amount = int(request.form['loan_amount'])
    employment_status = request.form['employment_status']

    # Initialize result and reasons list
    reasons = []
    result = "Accepted"

    # Check for rejection conditions
    if credit_score < 650:
        reasons.append("Credit score is too low (below 650).")
    if income < 3000:
        reasons.append("Monthly income is too low (below 3000).")
    if loan_amount > income * 5:
        reasons.append("Requested loan amount is too high compared to your income.")
    if employment_status.lower() == "unemployed":
        reasons.append("Applicant is currently unemployed.")

    # If any reason exists, mark as rejected
    if len(reasons) > 0:
        result = "Rejected"
    else:
        reasons.append("All eligibility criteria are satisfied. Loan approved successfully!")

    return render_template('result.html', result=result, reasons=reasons)

if __name__ == '__main__':
    app.run(debug=True)
