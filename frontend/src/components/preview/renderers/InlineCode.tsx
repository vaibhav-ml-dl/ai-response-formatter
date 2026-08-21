import type { ReactNode } from "react";

type InlineCodeProps = {
  children: ReactNode;
};

function InlineCode({
  children,
}: InlineCodeProps) {
  return (
    <code
      className="
        rounded-md
        bg-slate-100
        px-1.5
        py-1
        font-mono
        text-sm
        text-pink-600
      "
    >
      {children}
    </code>
  );
}

export default InlineCode;