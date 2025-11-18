import { useState } from "react";

export default function Dashboard() {
  const [form, setForm] = useState({
    height: "",
    age: "",
    weight: "",
    goal: "",
    gender: ""
  });

  const [result, setResult] = useState(null);

  const submit = async () => {
    const token = localStorage.getItem("token");

    // Make sure token exists
    if (!token) {
      alert("You must be logged in!");
      return;
    }

    // Call the Flask backend on port 5000
    const res = await fetch("http://localhost:5000/api/getPlan", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${token}` // include Bearer
      },
      body: JSON.stringify(form)
    });

    if (!res.ok) {
      const err = await res.json();
      alert(`Error: ${err.error}`);
      return;
    }

    const data = await res.json();
    setResult(data);
  };

  return (
    <div className="p-10">
      <h2 className="text-3xl mb-4">Generate Your Diet & Workout Plan</h2>

      <div className="grid w-60 gap-2">
        <input placeholder="Height (cm)" onChange={e => setForm({ ...form, height: e.target.value })} className="border p-2" />
        <input placeholder="Age" onChange={e => setForm({ ...form, age: e.target.value })} className="border p-2" />
        <input placeholder="Weight (kg)" onChange={e => setForm({ ...form, weight: e.target.value })} className="border p-2" />
        <input placeholder="Goal (gain/lose)" onChange={e => setForm({ ...form, goal: e.target.value })} className="border p-2" />
        <input placeholder="Gender" onChange={e => setForm({ ...form, gender: e.target.value })} className="border p-2" />
      </div>

      <button className="bg-purple-600 text-white px-4 py-2 mt-4 cursor-pointer" onClick={submit}>
        Generate Plan
      </button>

      {result && result.plan && (
        <pre className="bg-gray-100 p-4 mt-4 rounded">{result.plan}</pre>
      )}
    </div>
  );
}
