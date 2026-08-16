import { useEffect, useState } from "react";

export default function Settings() {
  const [provider, setProvider] = useState("anthropic");

  useEffect(() => {
    const saved = localStorage.getItem("llm_provider");

    if (saved) {
      setProvider(saved);
    }
  }, []);

  function changeProvider(value: string) {
    setProvider(value);

    localStorage.setItem("llm_provider", value);
  }

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Settings</h1>

          <p>Platform and LLM configuration.</p>
        </div>
      </div>

      <section className="panel">
        <h2>LLM Provider</h2>

        <div className="form-field">
          <label>Active Provider</label>

          <select
            value={provider}
            onChange={(event) => changeProvider(event.target.value)}
          >
            <option value="anthropic">Anthropic</option>

            <option value="openai">OpenAI</option>

            <option value="vertex">Google Vertex AI</option>
          </select>
        </div>

        <div className="provider-status">
          <span className="status-dot" />
          Provider configured as:
          <strong>{provider}</strong>
        </div>
      </section>
    </div>
  );
}
