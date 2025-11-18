import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

export default function Login() {
  const [data, setData] = useState({ email: "", password: "" });
  const nav = useNavigate();

  const login = async () => {
    const res = await fetch("/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    });

    const json = await res.json();
    if (json.token) {
      localStorage.setItem("token", json.token);
      nav("/dashboard");
    } else alert(json.error);
  };

  return (
    <div className="p-10">
      <h1 className="text-3xl mb-4">Login</h1>

      <input placeholder="Email" className="border p-2 mb-2 w-60"
        onChange={e => setData({ ...data, email: e.target.value })}
      />

      <input placeholder="Password" type="password" className="border p-2 mb-2 w-60"
        onChange={e => setData({ ...data, password: e.target.value })}
      />

      <button className="bg-green-600 text-white px-4 py-2" onClick={login}>
        Login
      </button>

      <p className="mt-4">New user? <Link to="/signup">Signup</Link></p>
    </div>
  );
}
