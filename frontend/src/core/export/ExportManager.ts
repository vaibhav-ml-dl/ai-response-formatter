import type { ExportFormat } from "./ExportTypes";
import { exportHTML } from "../../services/export";
import { exportPDF } from "./PdfExporter";
import { exportDOCX } from "./DocxExporter";
import { exportMarkdown } from "./MarkdownExporter";

import type { ExportContext } from "./ExportContext";



class ExportManager {
  static async export(
    format: ExportFormat,
    html: string,
    fileName = "mathspaste"
  ) {
    const context: ExportContext = {
      html,

      fileName,

      title: "MathsPaste Export",

      appVersion: "1.0.0",

      createdAt: new Date(),
    };

    switch (format) {
      case "html":
        return exportHTML(
    context.html
        );

      case "pdf":
        return exportPDF(context);

      case "docx":
        return exportDOCX(context);

      case "markdown":
        return exportMarkdown(context);

      default:
        throw new Error(
          `Unsupported export format: ${format}`
        );
    }
  }
}

export default ExportManager;