<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI Health & Diet Advisor</title>

<style>
*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial,sans-serif;
}

body{
    background:linear-gradient(135deg,#43cea2,#185a9d);
    min-height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    padding:20px;
}

.container{
    background:white;
    width:500px;
    max-width:100%;
    padding:30px;
    border-radius:15px;
    box-shadow:0 8px 20px rgba(0,0,0,0.2);
}

h1{
    text-align:center;
    margin-bottom:20px;
    color:#185a9d;
}

input,select{
    width:100%;
    padding:12px;
    margin:10px 0;
    border:1px solid #ccc;
    border-radius:8px;
}

button{
    width:100%;
    padding:12px;
    background:#185a9d;
    color:white;
    border:none;
    border-radius:8px;
    font-size:16px;
    cursor:pointer;
}

button:hover{
    background:#12497c;
}

.result{
    margin-top:20px;
    padding:15px;
    background:#f4f4f4;
    border-radius:10px;
    display:none;
}

.result h2{
    color:#185a9d;
    margin-bottom:10px;
}

.result p{
    margin:8px 0;
    line-height:1.5;
}
</style>
</head>

<body>

<div class="container">

<h1>🥗 AI Health & Diet Advisor</h1>

<input type="number" id="age" placeholder="Age">
<select id="gender">
    <option value="">Select Gender</option>
    <option>Male</option>
    <option>Female</option>
</select>

<input type="number" id="height" placeholder="Height (cm)">
<input type="number" id="weight" placeholder="Weight (kg)">

<select id="goal">
    <option value="">Select Goal</option>
    <option>Weight Loss</option>
    <option>Weight Gain</option>
    <option>Maintain Weight</option>
</select>

<button onclick="generatePlan()">Generate Plan</button>

<div class="result" id="result"></div>

</div>

<script>
// === IMPORTANT: Replace with your actual Gemini API key ===
const API_KEY = process.env.GEMINI_API_KEY;;   // ← Change this!

async function generatePlan() {

    let age = document.getElementById("age").value;
    let gender = document.getElementById("gender").value;
    let height = document.getElementById("height").value;
    let weight = document.getElementById("weight").value;
    let goal = document.getElementById("goal").value;

    if (!age || !gender || !height || !weight || !goal) {
        alert("Please fill all fields.");
        return;
    }

    const resultDiv = document.getElementById("result");
    resultDiv.style.display = "block";
    resultDiv.innerHTML = "<h2>Generating AI Plan...</h2>";

    const prompt = `
Create a personalized health and diet plan.

Age: ${age}
Gender: ${gender}
Height: ${height} cm
Weight: ${weight} kg
Goal: ${goal}

Give:
1. BMI Analysis
2. Daily Calories
3. Water Intake
4. Diet Plan
5. Workout Plan
6. Sleep Recommendation
7. Health Tips

Format the response in HTML.
`;

    try {
        const response = await fetch(
            `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${GEMINI_API_KEY}`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    contents: [
                        {
                            parts: [
                                { text: prompt }
                            ]
                        }
                    ]
                })
            }
        );

        if (!response.ok) {
            throw new Error(`HTTP Error: ${response.status}`);
        }

        const data = await response.json();

        let aiResponse = "No response received.";

        if (data.candidates?.[0]?.content?.parts?.[0]?.text) {
            aiResponse = data.candidates[0].content.parts[0].text;
        }

        resultDiv.innerHTML = `
            <h2>AI Health Report</h2>
            ${aiResponse}
        `;

    } catch (error) {
        console.error(error);
        resultDiv.innerHTML = `
            <h2>Error</h2>
            <p style="color:red;">
                Failed to generate plan. Please check your API key and internet connection.
            </p>
        `;
    }
}
</script>

</body>
</html>
