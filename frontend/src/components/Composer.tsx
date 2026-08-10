import { FormEvent, useState } from "react";

interface ComposerProps {
  disabled: boolean;
  onSend: (message: string) => Promise<void>;
}

export function Composer({ disabled, onSend }: ComposerProps) {
  const [message, setMessage] = useState("");

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const nextMessage = message.trim();
    if (!nextMessage) {
      return;
    }
    setMessage("");
    await onSend(nextMessage);
  }

  return (
    <form className="composer" onSubmit={handleSubmit}>
      <textarea
        aria-label="Message"
        disabled={disabled}
        value={message}
        onChange={(event) => setMessage(event.target.value)}
        placeholder="输入问题，例：计算 2 + 3 * 4，或询问知识库内容"
      />
      <button disabled={disabled || message.trim().length === 0} type="submit">
        Send
      </button>
    </form>
  );
}
