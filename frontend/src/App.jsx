import { useState } from "react";
import axios from "axios";

function App() {
  const [file, setFile] = useState(null);
  const [outputJSON, setOutputJSON] = useState(null);

  const handleUpload = async () => {
    if (!file) return;
    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await axios.post("http://localhost:5000/upload", formData);
      setOutputJSON(response.data);
    } catch (err) {
      console.error(err);
      alert("Upload failed. Check console.");
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>Log Analyzer</h1>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload}>Upload & Analyze</button>

      {outputJSON && (
        <div style={{ marginTop: "20px" }}>
          <h2>Redacted Log</h2>
          <pre style={{ background: "#000", color: "#fff", padding: "10px", maxHeight: "400px", overflowY: "scroll" }}>
            {outputJSON.redacted_log}
          </pre>

          <h2>Analysis</h2>
          <pre style={{ background: "#111", color: "#0f0", padding: "10px" }}>
            {JSON.stringify(outputJSON.analysis, null, 2)}
          </pre>
        </div>
      )}
    </div>
  );
}

export default App;
