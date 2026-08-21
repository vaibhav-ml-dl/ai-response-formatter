import type { ReactNode } from "react";

type BlockQuoteProps = {
  children: ReactNode;
};

function BlockQuote({
  children,
}: BlockQuoteProps) {
  return (
    <blockquote
      className="
        my-8
        rounded-r-xl
        border-l-4
        border-blue-500
        bg-blue-50
        px-6
        py-4
        text-slate-700
        italic
        shadow-sm
      "
    >
      {children}
    </blockquote>
  );
}

export default BlockQuote;