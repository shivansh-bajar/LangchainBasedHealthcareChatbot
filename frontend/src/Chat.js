import React, { useState } from "react";
import axios from "axios";

export default function Chat() {
  const [question, setQuestion] = useState("");
  const [chat, setChat] = useState([]);

  const sendQuestion = async () => {
    if (!question) return;
    const res = await axios.post("http://localhost:8000/ask", { question });
    setChat([...chat, { q: question, a: res.data.answer }]);
    setQuestion("");
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Healthcare Chatbot</h2>
      <input
        type="text"
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask a health question..."
        style={{ width: "60%", marginRight: "10px" }}
      />
      <button onClick={sendQuestion}>Ask</button>
      <div style={{ marginTop: "20px" }}>
        {chat.map((c, i) => (
          <div key={i}>
            <b>You:</b> {c.q} <br />
            <b>Bot:</b> {c.a} <hr />
          </div>
        ))}
      </div>
    </div>
  );
}
