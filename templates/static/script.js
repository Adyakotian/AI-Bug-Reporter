async function predictBug() {
    const description =
        document.getElementById("description").value.trim();

    const result = document.getElementById("result");

    if (description === "") {
        result.textContent = "Please enter a bug description.";
        return;
    }

    result.textContent = "Analyzing bug...";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                description: description
            })
        });

        const data = await response.json();

        if (data.error) {
            result.textContent = data.error;
            return;
        }

        result.textContent = "";

        const heading = document.createElement("h3");
        heading.textContent = "Analysis Result";

        const category = document.createElement("p");
        category.textContent =
            "Bug Category: " + data.category;

        const confidence = document.createElement("p");
        confidence.textContent =
            "Model Confidence: " + data.confidence + "%";

        const department = document.createElement("p");
        department.textContent =
            "Suggested Department: " + data.department;

        result.append(heading, category, confidence, department);

    } catch (error) {
        result.textContent =
            "Unable to analyze the bug. Please try again.";
    }
}

function clearData() {
    document.getElementById("description").value = "";
    document.getElementById("result").textContent = "";
}