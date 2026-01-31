import { useEffect, useState } from "react";

function App() {
  const [trips, setTrips] = useState([]);
  const [destination, setDestination] = useState("");
  const [days, setDays] = useState("");

  useEffect(() => {
    fetch("http://localhost:5000/trips")
      .then(res => res.json())
      .then(data => setTrips(data));
  }, []);

  const addTrip = () => {
    fetch("http://localhost:5000/trips", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ destination, days })
    }).then(() => window.location.reload());
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Smart Travel Planner</h2>

      <input
        placeholder="Destination"
        onChange={e => setDestination(e.target.value)}
      />
      <input
        type="number"
        placeholder="Days"
        onChange={e => setDays(e.target.value)}
      />
      <button onClick={addTrip}>Add Trip</button>

      <ul>
        {trips.map(t => (
          <li key={t.id}>
            {t.destination} - {t.days} days
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
