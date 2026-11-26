// Select page elements
const inputText = document.getElementById("inputText");
const charCount = document.getElementById("charCount");
const summarizeBtn = document.getElementById("summarizeBtn");
const clearBtn = document.getElementById("clearBtn");
const copyBtn = document.getElementById("copyBtn");
const errorBox = document.getElementById("errorBox");
const loadingBox = document.getElementById("loadingBox");
const resultSection = document.getElementById("resultSection");
const summaryOutput = document.getElementById("summaryOutput");

// Update character counter as the student types or pastes text
inputText.addEventListener("input", () => {
  const count = inputText.value.length;
  charCount.textContent = `${count} character${count === 1 ? "" : "s"}`;
});

// Helper function to show an error message
function showError(message) {
  errorBox.textContent = message;
  errorBox.classList.remove("hidden");
}

// Helper function to hide the error message
function hideError() {
  errorBox.textContent = "";
  errorBox.classList.add("hidden");
}

// Summarize button click handler
summarizeBtn.addEventListener("click", async () => {
  hideError();

  const text = inputText.value.trim();
  const selectedLength = document.querySelector('input[name="summaryLength"]:checked').value;

  // Basic client-side checks before calling the backend
  if (!text) {
    showError("Please paste some text before clicking Summarize.");
    return;
  }

  if (text.length < 30) {
    showError("Your text is too short. Please enter at least 30 characters.");
    return;
  }

  // Show loading state and disable button while waiting
  loadingBox.classList.remove("hidden");
  summarizeBtn.disabled = true;
  resultSection.classList.add("hidden");

  try {
    const response = await fetch("/summarize", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        text: text,
        length: selectedLength,
      }),
    });

    const data = await response.json();

    if (!response.ok) {
      showError(data.error || "Unable to generate summary. Please try again.");
      return;
    }

    // Display the AI-generated summary
    summaryOutput.textContent = data.summary;
    resultSection.classList.remove("hidden");
    copyBtn.textContent = "Copy Summary";
  } catch (error) {
    showError(
      "Could not reach the StudyLite server. Make sure the Flask app is running and check your connection."
    );
  } finally {
    loadingBox.classList.add("hidden");
    summarizeBtn.disabled = false;
  }
});

// Copy Summary button click handler
copyBtn.addEventListener("click", async () => {
  const summaryText = summaryOutput.textContent.trim();
  if (!summaryText) return;

  try {
    await navigator.clipboard.writeText(summaryText);
    copyBtn.textContent = "Copied!";
    setTimeout(() => {
      copyBtn.textContent = "Copy Summary";
    }, 2000);
  } catch (error) {
    showError("Could not copy automatically. Please select and copy the summary manually.");
  }
});

// Clear button click handler
clearBtn.addEventListener("click", () => {
  inputText.value = "";
  charCount.textContent = "0 characters";
  summaryOutput.textContent = "";
  resultSection.classList.add("hidden");
  hideError();
});
