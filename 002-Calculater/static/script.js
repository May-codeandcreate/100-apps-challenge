
// Get HTML elements
const expressionDisplay = document.getElementById("expression");
const resultDisplay = document.getElementById("result");
const buttons = document.querySelectorAll(".buttons button");

// Store the current expression
let expression = "";
let justCalculated = false;


// Update the display
function updateDisplay() {
    expressionDisplay.textContent = expression;
}


// Handle number and operator input
function appendValue(value) {

    // Start a new expression after calculation
    if (justCalculated) {
        if ("0123456789.".includes(value)) {
            expression = "";
        }
        justCalculated = false;
    }

    expression += value;
    updateDisplay();
}


// Clear all input
function clearDisplay() {
    expression = "";
    resultDisplay.textContent = "0";
    updateDisplay();
    justCalculated = false;
}


// Delete the last character
function deleteLast() {
    expression = expression.slice(0, -1);
    updateDisplay();
    justCalculated = false;
}


// Calculate using Python backend
async function calculateExpression() {

    if (!expression.trim()) {
        return;
    }

    try {
        const response = await fetch("/calculate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                expression: expression
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Calculation failed.");
        }

        resultDisplay.textContent = data.result;
        justCalculated = true;

    } catch (error) {
        resultDisplay.textContent = "Error";
        console.error(error);
    }
}


// Handle button clicks
buttons.forEach(button => {

    button.addEventListener("click", () => {

        const value = button.dataset.value;
        const action = button.dataset.action;

        if (action === "clear") {
            clearDisplay();

        } else if (action === "delete") {
            deleteLast();

        } else if (action === "calculate") {
            calculateExpression();

        } else if (value !== undefined) {
            appendValue(value);
        }

    });

});
