async function matchResume() {
    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;
    const resume = document.getElementById("resume").value;
    const job_title = document.getElementById("job_title").value;
    const company = document.getElementById("company").value;
    const job_desc = document.getElementById("job_desc").value;
    
    if (!resume || !job_desc) {
        alert("Please fill resume and job description");
        return;
    }
    
    const payload = {
        resume: { name, email, content: resume },
        job: { title: job_title, company, description: job_desc }
    };
    
    try {
        const response = await fetch("http://localhost:8000/match", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
        
        const result = await response.json();
        displayResults(result);
    } catch (error) {
        alert("Error connecting to server. Make sure backend is running.");
    }
}

function displayResults(result) {
    const resultsDiv = document.getElementById("results");
    resultsDiv.innerHTML = `
        <div class="score">Match Score: ${result.match_score}%</div>
        <div class="skills-list">
            <h3>✓ Skills You Have:</h3>
            <p>${result.found_skills.join(", ") || "None found"}</p>
        </div>
        <div class="skills-list">
            <h3>✗ Skills You Need:</h3>
            <p>${result.missing_skills.join(", ") || "All covered!"}</p>
        </div>
        <div class="skills-list">
            <h3>💡 Recommendations:</h3>
            <p>${result.recommendations.join("<br>")}</p>
        </div>
    `;
    resultsDiv.classList.add("show");
}