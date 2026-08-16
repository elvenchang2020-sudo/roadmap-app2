import type { ButtonHTMLAttributes, MouseEventHandler } from "react";
import "./ButtonSecondary.css";

export interface ButtonSecondaryProps {
  label: string;
  type?: ButtonHTMLAttributes<HTMLButtonElement>["type"];
  onClick?: MouseEventHandler<HTMLButtonElement>;
  disabled?: boolean;
  className?: string;
}

export const ButtonSecondary = ({
  label,
  type = "button",
  onClick,
  disabled = false,
  className = "",
}: ButtonSecondaryProps) => {
  return (
    <button
      type={type}
      onClick={onClick}
      disabled={disabled}
      className={`button-secondary ${className}`.trim()}
    >
      <span className="label">{label}</span>
    </button>
  );
};
