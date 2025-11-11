// Wait until DOM is fully loaded
document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("loanForm");
  const submitButton = document.getElementById("submitBtn");

  if (form) {
    form.addEventListener("submit", function (event) {
      // Get all form fields
      const income = document.getElementById("income").value.trim();
      const creditScore = document.getElementById("credit_score").value.trim();
      const loanAmount = document.getElementById("loan_amount").value.trim();

      // Basic validation before sending to backend
      if (income === "" || creditScore === "" || loanAmount === "") {
        alert("⚠️ Please fill all required fields!");
        event.preventDefault();
        return;
      }

      if (isNaN(income) || isNaN(creditScore) || isNaN(loanAmount)) {
        alert("❌ Please enter numeric values for Income, Credit Score, and Loan Amount!");
        event.preventDefault();
        return;
      }

      // Optional: disable button to prevent multiple submissions
      submitButton.disabled = true;
      submitButton.innerText = "Processing...";
    });
  }
});
