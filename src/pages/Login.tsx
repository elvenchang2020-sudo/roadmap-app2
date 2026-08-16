import { useState } from "react";
import type { FormEvent } from "react";
import { ButtonPrimary } from "../components/ButtonPrimary";
import { Input } from "../components/Input";
import "./Login.css";

interface LoginProps {
  onSignup: () => void;
  onLogin: (accountId: string) => void;
}

export const Login = ({ onSignup, onLogin }: LoginProps) => {
  const [accountId, setAccountId] = useState("");
  const [password, setPassword] = useState("");

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    console.log({ accountId, password });
    onLogin(accountId);
  };

  return (
    <main className="login">
      <div className="login__signup">
        <ButtonPrimary
          className="login__button login__button--signup"
          label="Sign up"
          type="button"
          onClick={onSignup}
        />
      </div>

      <section className="login__content" aria-labelledby="login-title">
        <h1 id="login-title" className="login__title">
          Welcome to Anime Logs
        </h1>

        <form className="login__form" onSubmit={handleSubmit}>
          <div className="login__field">
            <label className="login__field-label" htmlFor="account-id">
              Account ID:
            </label>
            <Input
              id="account-id"
              name="accountId"
              type="text"
              value={accountId}
              onChange={(event) => setAccountId(event.target.value)}
              placeholder="enter here..."
              className="login__input"
            />
          </div>

          <div className="login__field">
            <label className="login__field-label" htmlFor="password">
              Password:
            </label>
            <Input
              id="password"
              name="password"
              type="password"
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              placeholder="enter here..."
              className="login__input"
            />
          </div>

          <a className="login__forgot-password" href="#forgot-password">
            Forgot your password?
          </a>

          <ButtonPrimary
            className="login__button login__button--submit"
            label="Log in"
            type="submit"
          />
        </form>
      </section>
    </main>
  );
};
