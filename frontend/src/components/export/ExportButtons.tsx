import Button from "../ui/button";

import type {
  ExportFormat,
} from "../../core/export/ExportTypes";

type ExportButtonsProps = {
  onExport: (
    format: ExportFormat
  ) => void;
};

const exportOptions: {
  label: string;
  format: ExportFormat;
}[] = [
  {
    label: "HTML",
    format: "html",
  },
  {
    label: "PDF",
    format: "pdf",
  },
  {
    label: "DOCX",
    format: "docx",
  },
  {
    label: "Markdown",
    format: "markdown",
  },
];

function ExportButtons({
  onExport,
}: ExportButtonsProps) {
  return (
    <div className="mt-8 flex flex-wrap gap-4">
      {exportOptions.map((option) => (
        <Button
          key={option.format}
          onClick={() =>
            onExport(option.format)
          }
        >
          {option.label}
        </Button>
      ))}
    </div>
  );
}

export default ExportButtons;