import { useState } from "react";
import axios from "axios";

function App() {
  const [query, setQuery] = useState("");
  const [result, setResult] = useState(null);

  const askAgent = async () => {
    const res = await axios.get("http://localhost:8000/ask", { params: { query }});
    setResult(res.data);
  };

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold">Knowledge Navigator</h1>
      <input
        className="border p-2 mr-2"
        value={query}
        onChange={e => setQuery(e.target.value)}
        placeholder="Ask something..."
      />
      <button onClick={askAgent} className="bg-blue-500 text-white px-4 py-2 rounded">
        Ask
      </button>
      {result && <pre className="mt-4 bg-gray-100 p-4 rounded">{JSON.stringify(result, null, 2)}</pre>}
    </div>
  );
}

export default App;
