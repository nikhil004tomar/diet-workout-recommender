import { useState } from "react";
import { Link } from "react-router-dom";

export default function Signup() {
  const [data, setData] = useState({ name: "", email: "", password: "" });

  const submit = async () => {
    const res = await fetch("/signup", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    });

    const json = await res.json();
    alert(json.message || json.error);
  };

  return (
    <div className="p-10">
      <h1 className="text-3xl mb-4">Signup</h1>

      <input placeholder="Name"
        className="border p-2 mb-2 w-60"
        onChange={e => setData({ ...data, name: e.target.value })}
      />

      <input placeholder="Email"
        className="border p-2 mb-2 w-60"
        onChange={e => setData({ ...data, email: e.target.value })}
      />

      <input placeholder="Password" type="password"
        className="border p-2 mb-2 w-60"
        onChange={e => setData({ ...data, password: e.target.value })}
      />

      <button className="bg-blue-500 text-white px-4 py-2" onClick={submit}>
        Create Account
      </button>

      <p className="mt-4">Already have an account? <Link to="/">Login</Link></p>
    </div>
  );
}
