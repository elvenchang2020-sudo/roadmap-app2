import type { ButtonHTMLAttributes, MouseEventHandler } from "react";
import "./ButtonPrimary.css";

export interface ButtonPrimaryProps {
  label: string;
  type?: ButtonHTMLAttributes<HTMLButtonElement>["type"];
  onClick?: MouseEventHandler<HTMLButtonElement>;
  disabled?: boolean;
  className?: string;
}

export const ButtonPrimary = ({
  label,
  type = "button",
  onClick,
  disabled = false,
  className = "",
}: ButtonPrimaryProps) => {
  return (
    <button
      type={type}
      onClick={onClick}
      disabled={disabled}
      className={`button-primary ${className}`.trim()}
    >
      <span className="label">{label}</span>
    </button>
  );
};
