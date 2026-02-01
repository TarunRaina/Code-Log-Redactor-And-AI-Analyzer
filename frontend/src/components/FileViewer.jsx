import React from "react";

const FileViewer = ({ text }) => {
  if (!text) return null;

  return (
    <div
      style={{
        backgroundColor: "#1e1e1e",
        color: "#d4d4d4",
        padding: "1rem",
        marginTop: "1rem",
        maxHeight: "70vh",
        overflowY: "auto",
        whiteSpace: "pre-wrap",
        wordBreak: "break-word",
        borderRadius: "8px",
        fontFamily: "monospace",
        boxShadow: "0 4px 8px rgba(0,0,0,0.1)",
      }}
    >
      {text}
    </div>
  );
};

export default FileViewer;
