async function matchJob() {

    let fileInput = document.getElementById("resume");
    let jobDescription = document.getElementById("jobDescription").value;
    let jobResult = document.getElementById("jobResult");

    if (fileInput.files.length === 0) {
        jobResult.innerHTML = "Please upload your resume first!";
        return;
    }

    if (jobDescription.trim() === "") {
        jobResult.innerHTML = "Please enter a job description!";
        return;
    }

    let formData = new FormData();

    formData.append("resume", fileInput.files[0]);
    formData.append("job_description", jobDescription);

    jobResult.innerHTML = "Matching your resume with the job...";

    try {

        let response = await fetch("http://127.0.0.1:5000/match-job", {
            method: "POST",
            body: formData
        });

        let data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        jobResult.innerHTML = `
            <h3>Job Match Score: ${data.match_score}%</h3>
            <h3>Matching Skills:</h3>
            <p>${data.matching_skills.join(", ") || "None"}</p>
            <h3>Missing Skills:</h3>
            <p>${data.missing_skills.join(", ") || "None"}</p>
        `;

    } catch (error) {
        jobResult.innerHTML = "Error: " + error.message;
    }
}