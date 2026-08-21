import type { ClipboardEvent } from "react";

import Card from "../ui/Card";

type PasteBoxProps = {
  value: string;
  onChange: (value: string) => void;
  onFormat: () => void;
};

function htmlToMathsPasteText(html: string): string {
  const parser = new DOMParser();

  const document = parser.parseFromString(
    html,
    "text/html",
  );

  const mathElements = Array.from(
    document.querySelectorAll<HTMLElement>(
      "[data-math-source]",
    ),
  );

  mathElements.forEach((element) => {
    const mathSource =
      element.getAttribute("data-math-source");

    if (!mathSource) {
      return;
    }

    /*
    Replace rendered AI math with the original
    LaTeX stored by the source website.

    We use square brackets because the existing
    MathsPaste MathNormalizer already understands
    this input format.
    */
    const mathText = `\n\n[\n${mathSource}\n]\n\n`;

    element.replaceWith(
      document.createTextNode(mathText),
    );
  });

  /*
  Convert common copied HTML elements into
  readable plain text / Markdown-like text.
  */
  document
    .querySelectorAll("h1, h2, h3, h4, h5, h6")
    .forEach((element) => {
      const level = Number(
        element.tagName.substring(1),
      );

      const prefix =
        "#".repeat(level);

      element.replaceWith(
        document.createTextNode(
          `\n\n${prefix} ${element.textContent ?? ""}\n\n`,
        ),
      );
    });

  document
    .querySelectorAll("p")
    .forEach((element) => {
      element.replaceWith(
        document.createTextNode(
          `\n\n${element.textContent ?? ""}\n\n`,
        ),
      );
    });

  document
    .querySelectorAll("strong, b")
    .forEach((element) => {
      const text =
        element.textContent ?? "";

      element.replaceWith(
        document.createTextNode(
          `**${text}**`,
        ),
      );
    });

  document
    .querySelectorAll("em, i")
    .forEach((element) => {
      const text =
        element.textContent ?? "";

      element.replaceWith(
        document.createTextNode(
          `*${text}*`,
        ),
      );
    });

  document
    .querySelectorAll("br")
    .forEach((element) => {
      element.replaceWith(
        document.createTextNode("\n"),
      );
    });

  return (
    document.body.textContent
      ?.replace(/\r\n/g, "\n")
      .replace(/\r/g, "\n")
      .replace(/\u00A0/g, " ")
      .replace(/\u200B/g, "")
      .replace(/\u200C/g, "")
      .replace(/\u200D/g, "")
      .replace(/\uFEFF/g, "")
      .replace(/\n{3,}/g, "\n\n")
      .trim() ?? ""
  );
}

function PasteBox({
  value,
  onChange,
  onFormat,
}: PasteBoxProps) {
  function handlePaste(
    event: ClipboardEvent<HTMLTextAreaElement>,
  ) {
    const htmlText =
      event.clipboardData.getData("text/html");

    /*
    If copied content contains the original math
    source, use HTML instead of the broken
    text/plain representation.
    */
    if (
      htmlText &&
      htmlText.includes("data-math-source")
    ) {
      event.preventDefault();

      const convertedText =
        htmlToMathsPasteText(htmlText);

      const textarea =
        event.currentTarget;

      const start =
        textarea.selectionStart;

      const end =
        textarea.selectionEnd;

      const nextValue =
        value.slice(0, start) +
        convertedText +
        value.slice(end);

      onChange(nextValue);

      requestAnimationFrame(() => {
        const cursorPosition =
          start + convertedText.length;

        textarea.selectionStart =
          cursorPosition;

        textarea.selectionEnd =
          cursorPosition;
      });
    }

    /*
    If there is no data-math-source attribute,
    normal browser paste continues unchanged.
    */
  }

  return (
    <Card>
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold">
            Paste AI Response
          </h2>

          <p className="mt-1 text-sm text-slate-500">
            Paste any AI response here.
          </p>
        </div>

        <button
          type="button"
          onClick={() => onChange("")}
          className="rounded-lg border px-4 py-2 hover:border-blue-600"
        >
          Clear
        </button>
      </div>

      <textarea
        value={value}
        onChange={(event) => onChange(event.target.value)}
        onPaste={handlePaste}
        placeholder="Paste your AI response..."
        className="mt-6 h-[500px] w-full rounded-xl border p-5 outline-none focus:border-blue-600"
      />

      <div className="mt-6 flex items-center justify-between">
        <div className="text-sm text-slate-500">
          Characters : {value.length}
        </div>

        <button
          type="button"
          onClick={onFormat}
          className="rounded-xl bg-blue-600 px-8 py-4 font-semibold text-white hover:bg-blue-700"
        >
          Format Response
        </button>
      </div>
    </Card>
  );
}

export default PasteBox;