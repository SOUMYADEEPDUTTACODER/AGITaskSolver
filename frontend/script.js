async function submitTask() {
  const fileInput = document.getElementById("fileInput");
  const predictionBox = document.getElementById("predictionBox");

  if (!fileInput.files[0]) {
    alert("Please select a task .json file first.");
    return;
  }

  const file = fileInput.files[0];
  const text = await file.text();
  const taskJson = JSON.parse(text);

  try {
    const res = await fetch("/api/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(taskJson)
    });

    const data = await res.json();
    predictionBox.textContent = JSON.stringify(data.prediction, null, 2);
  } catch (err) {
    predictionBox.textContent = "❌ Error occurred:\n" + err.message;
  }
}
