import { useEffect, useState } from "react";

function App() {
  const [transactions, setTransactions] = useState([]);
  const [description, setDescription] = useState("");
  const [amount, setAmount] = useState("");
  const [date, setDate] = useState("");


  // připojení na backend
  useEffect(() => {
    fetch("http://127.0.0.1:8000/transactions")
    //res je respond object, a res.json mění object na javascript
      .then((res) => res.json())
      //update react state s transakcí
      .then((data) => setTransactions(data))
    // vypisuje chybovou hlášku do konzole
      .catch((err) => console.error("Error fetching:", err));
  }, []);

  return (
    // hlavní stránka
    <div style={{ padding: "2rem" }}>
      <h1>💰 Budget Tracker</h1>
      <h2>Transactions</h2>
      <ul>
        {transactions.length > 0 ? (
          transactions.map((t, i) => (
            <li key={i}>
              {t.date} — {t.description} — ${t.amount}
            </li>
          ))
        ) : (
          <p>No transactions yet.</p>
        )}
      </ul>
    </div>
  );
}
// npm run dev do konzole pro start serveru
export default App;
