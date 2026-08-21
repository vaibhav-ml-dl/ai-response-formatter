import { useState } from "react";

import { Prism as SyntaxHighlighter } from "react-syntax-highlighter";
import { oneDark } from "react-syntax-highlighter/dist/esm/styles/prism";

type CodeBlockProps = {
  language: string;
  code: string;
};

function CodeBlock({
  language,
  code,
}: CodeBlockProps) {
  const [copied, setCopied] = useState(false);

  async function handleCopy() {
    await navigator.clipboard.writeText(code);

    setCopied(true);

    setTimeout(() => {
      setCopied(false);
    }, 2000);
  }

  return (
    <div
      className="my-6 overflow-hidden rounded-xl border border-slate-700"
    >
      <div className="flex items-center justify-between bg-slate-900 px-4 py-3">
        <span className="text-sm font-medium text-slate-300">
          {language || "text"}
        </span>

        <button
          type="button"
          data-export-ignore="true"
          onClick={handleCopy}
          className="rounded-md bg-slate-700 px-3 py-1 text-sm text-white transition hover:bg-slate-600"
        >
          {copied ? "Copied" : "Copy"}
        </button>
      </div>

      <SyntaxHighlighter
        language={language || "text"}
        style={oneDark}
        customStyle={{
          margin: 0,
          borderRadius: 0,
          fontSize: "15px",
          padding: "20px",
        }}
        wrapLongLines
      >
        {code}
      </SyntaxHighlighter>
    </div>
  );
}

export default CodeBlock;