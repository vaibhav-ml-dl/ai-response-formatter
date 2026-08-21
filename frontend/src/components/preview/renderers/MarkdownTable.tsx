import type { ReactNode } from "react";

type MarkdownTableProps = {
  children: ReactNode;
};

function MarkdownTable({
  children,
}: MarkdownTableProps) {
  return (
    <div className="my-8 overflow-x-auto rounded-xl border border-slate-200 shadow-sm">
      <table className="min-w-full border-collapse bg-white text-sm">
        {children}
      </table>
    </div>
  );
}

export default MarkdownTable;