import { useState } from "react";
import type { FormEvent } from "react";
import { ButtonPrimary } from "../components/ButtonPrimary";
import { Input } from "../components/Input";
import "./Signup.css";

interface SignupProps {
  onLogin: () => void;
}

export const Signup = ({ onLogin }: SignupProps) => {
  const [accountId, setAccountId] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [error, setError] = useState("");

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();

    if (password !== confirmPassword) {
      setError("Passwords do not match.");
      return;
    }

    setError("");
    console.log({ accountId, password, confirmPassword });
    onLogin();
  };

  return (
    <main className="signup">
      <div className="signup__login">
        <ButtonPrimary
          className="signup__button"
          label="Log in"
          type="button"
          onClick={onLogin}
        />
      </div>

      <section className="signup__content" aria-labelledby="signup-title">
        <h1 id="signup-title" className="signup__title">
          Create your Anime Logs account
        </h1>

        <form className="signup__form" onSubmit={handleSubmit}>
          <div className="signup__field">
            <label className="signup__field-label" htmlFor="signup-account-id">
              Account ID:
            </label>
            <Input
              id="signup-account-id"
              name="accountId"
              type="text"
              value={accountId}
              onChange={(event) => setAccountId(event.target.value)}
              placeholder="enter here..."
              className="signup__input"
            />
          </div>

          <div className="signup__field">
            <label className="signup__field-label" htmlFor="signup-password">
              Password:
            </label>
            <Input
              id="signup-password"
              name="password"
              type="password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              placeholder="enter here..."
              className="signup__input"
            />
          </div>

          <div className="signup__field">
            <label
              className="signup__field-label"
              htmlFor="confirm-password"
            >
              Confirm Password:
            </label>
            <Input
              id="confirm-password"
              name="confirmPassword"
              type="password"
              value={confirmPassword}
              onChange={(event) => setConfirmPassword(event.target.value)}
              placeholder="enter here..."
              className="signup__input"
            />
          </div>

          {error && (
            <p className="signup__error" role="alert">
              {error}
            </p>
          )}

          <ButtonPrimary
            className="signup__button signup__button--submit"
            label="Sign up"
            type="submit"
          />
        </form>
      </section>
    </main>
  );
};
