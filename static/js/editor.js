const statusNode = document.getElementById("runtime-status");
const runButton = document.getElementById("run-code");
const clearButton = document.getElementById("clear-output");
const codeInput = document.getElementById("code-input");
const outputNode = document.getElementById("code-output");

let pyodidePromise = null;

async function getPyodide() {
  if (!pyodidePromise) {
    if (typeof loadPyodide !== "function") {
      throw new Error("Python ортасын жүктеу мүмкін болмады. Интернет байланысын тексер.");
    }
    pyodidePromise = loadPyodide();
  }
  return pyodidePromise;
}

getPyodide()
  .then(() => { statusNode.textContent = "Python дайын ✓"; })
  .catch((error) => { statusNode.textContent = "Жүктеу қатесі"; outputNode.textContent = error.message; });

runButton.addEventListener("click", async () => {
  runButton.disabled = true;
  runButton.textContent = "Орындалып жатыр...";
  outputNode.textContent = "";
  try {
    const pyodide = await getPyodide();
    let printed = "";
    pyodide.setStdout({ batched: (text) => { printed += text + "\n"; } });
    pyodide.setStderr({ batched: (text) => { printed += "ҚАТЕ: " + text + "\n"; } });
    const result = await pyodide.runPythonAsync(codeInput.value);
    outputNode.textContent = printed || (result === undefined || result === null ? "Бағдарлама орындалды. (Экранға шығару үшін print() қолдан.)" : String(result));
    if (printed && result !== undefined && result !== null) outputNode.textContent += String(result);
  } catch (error) {
    outputNode.textContent = "Қате:\n" + error;
  } finally {
    runButton.disabled = false;
    runButton.textContent = "▶ Кодты іске қосу";
  }
});

clearButton.addEventListener("click", () => { outputNode.textContent = ""; });
