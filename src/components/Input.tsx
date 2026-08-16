import type { ChangeEventHandler, HTMLInputTypeAttribute } from "react";
import "./Input.css";

export interface InputProps {
  id?: string;
  name?: string;
  type?: HTMLInputTypeAttribute;
  value?: string;
  onChange?: ChangeEventHandler<HTMLInputElement>;
  placeholder?: string;
  disabled?: boolean;
  className?: string;
}

export const Input = ({
  id,
  name,
  type = "text",
  value,
  onChange,
  placeholder,
  disabled = false,
  className = "",
}: InputProps) => {
  return (
    <input
      id={id}
      name={name}
      type={type}
      value={value}
      onChange={onChange}
      placeholder={placeholder}
      disabled={disabled}
      className={`input ${className}`.trim()}
    />
  );
};
