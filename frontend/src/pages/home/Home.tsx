import {
  useEffect,
  useRef,
  useState,
} from "react";

import Navbar from "../../components/layout/Navbar";
import Hero from "../../components/hero/Hero";
import Container from "../../components/layout/Container";
import Footer from "../../components/layout/Footer";

import PasteBox from "../../components/editor/PasteBox";
import Preview from "../../components/preview/Preview";
import ExportButtons from "../../components/export/ExportButtons";

import { formatAIResponse } from "../../services/formatter";

import ExportManager from "../../core/export/ExportManager";

import type {
  ExportFormat,
} from "../../core/export/ExportTypes";

import katexStyles from "katex/dist/katex.min.css?raw";

const BACKEND_URL =
  "http://127.0.0.1:8000";

function Home() {
  const [input, setInput] = useState("");
  const [output, setOutput] = useState("");

  const previewRef =
    useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!input.trim()) {
      setOutput("");
      return;
    }

    const timer = setTimeout(async () => {
      const result =
        await formatAIResponse(input);

      if (result.success) {
        setOutput(
          result.formatted_text
        );
      }
    }, 500);

    return () => clearTimeout(timer);
  }, [input]);

  async function handleFormat() {
    const result =
      await formatAIResponse(input);

    if (result.success) {
      setOutput(
        result.formatted_text
      );
    }
  }

  async function exportPDF() {
    if (!previewRef.current) {
      throw new Error(
        "Preview content is not available."
      );
    }

    const previewHTML =
      previewRef.current.innerHTML;

    /*
     * -------------------------------------------------------
     * Build export HTML with KaTeX CSS.
     *
     * React Preview already loads KaTeX CSS in the browser.
     * The backend only receives HTML, so we must explicitly
     * include the KaTeX stylesheet in the exported document.
     * -------------------------------------------------------
     */

    const html = `
<style>
${katexStyles}
</style>

<style>
/*
---------------------------------------------------------
MathsPaste PDF Export Overrides
---------------------------------------------------------
*/

[data-export-ignore="true"] {
    display: none !important;
}

img {
    max-width: 100% !important;
    width: auto !important;
    height: auto !important;
    max-height: 500px !important;
    object-fit: contain;
}

.katex-display {
    overflow-x: auto;
    overflow-y: hidden;
    padding: 8px 0;
}

.katex {
    font-size: 1.05em;
}
</style>

${previewHTML}
`;

    /*
     * -------------------------------------------------------
     * PDF EXPORT DEBUG
     * -------------------------------------------------------
     */

    console.log(
      "========== MATHSPASTE PDF EXPORT =========="
    );

    console.log(
      "Export HTML length:",
      html.length
    );

    console.log(
      "Contains Table:",
      html.includes("<table")
    );

    console.log(
      "Contains Python Code:",
      html.includes(
        "def calculate_square"
      )
    );

    console.log(
      "Contains KaTeX:",
      html.includes("katex")
    );

    console.log(
      "Contains Image:",
      html.includes("<img")
    );

    console.log(
      "Contains Link:",
      html.includes("<a")
    );

    console.log(
      "==========================================="
    );

    const response = await fetch(
      `${BACKEND_URL}/export/pdf`,
      {
        method: "POST",

        headers: {
          "Content-Type":
            "application/json",
        },

        body: JSON.stringify({
          html,

          file_name: "mathspaste",

          title: "MathsPaste Export",

          app_version: "1.0.0",

          created_at:
            new Date().toISOString(),
        }),
      }
    );

    if (!response.ok) {
      let message =
        "PDF export failed.";

      try {
        const error =
          await response.json();

        if (error?.detail) {
          message = error.detail;
        }
      } catch {
        // Keep default error message.
      }

      throw new Error(message);
    }

    const blob =
      await response.blob();

    const url =
      URL.createObjectURL(blob);

    const link =
      document.createElement("a");

    link.href = url;

    link.download =
      "mathspaste.pdf";

    document.body.appendChild(link);

    link.click();

    document.body.removeChild(link);

    URL.revokeObjectURL(url);
  }

  async function handleExport(
    format: ExportFormat
  ) {
    try {
      if (format === "pdf") {
        await exportPDF();
        return;
      }

      if (!previewRef.current) {
        return;
      }

      await ExportManager.export(
        format,
        previewRef.current.outerHTML
      );
    } catch (error) {
      console.error(
        "Export failed:",
        error
      );

      const message =
        error instanceof Error
          ? error.message
          : "Export failed.";

      alert(message);
    }
  }

  return (
    <>
      <Navbar />

      <Hero />

      <Container>
        <main className="pb-16">
          <div className="grid grid-cols-1 gap-8 lg:grid-cols-2">

            <PasteBox
              value={input}
              onChange={setInput}
              onFormat={handleFormat}
            />

            <Preview
              ref={previewRef}
              content={output}
            />

          </div>

          <ExportButtons
            onExport={handleExport}
          />
        </main>
      </Container>

      <Footer />
    </>
  );
}

export default Home;