import { useState } from "react";
import { AddViewingHistory } from "./pages/AddViewingHistory";
import { Home } from "./pages/Home";
import { Login } from "./pages/Login";
import { Signup } from "./pages/Signup";

type Page = "login" | "signup" | "home" | "add-viewing-history";

function App() {
  const [page, setPage] = useState<Page>("login");
  const [accountId, setAccountId] = useState("");

  const handleLogin = (loginAccountId: string) => {
    setAccountId(loginAccountId);
    setPage("home");
  };

  const handleLogout = () => {
    setAccountId("");
    setPage("login");
  };

  if (page === "signup") {
    return <Signup onLogin={() => setPage("login")} />;
  }

  if (page === "home") {
    return (
      <Home
        accountId={accountId}
        onLogout={handleLogout}
        onAddViewingHistory={() => setPage("add-viewing-history")}
      />
    );
  }

  if (page === "add-viewing-history") {
    return <AddViewingHistory onCancel={() => setPage("home")} />;
  }

  return (
    <Login
      onSignup={() => setPage("signup")}
      onLogin={handleLogin}
    />
  );
}

export default App;
