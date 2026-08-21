import type { ReactNode } from "react";

type TableProps = {
  children: ReactNode;
};

function Table({ children }: TableProps) {
  return (
    <div className="my-8 overflow-x-auto rounded-xl border border-slate-200 shadow-sm">

      <table className="min-w-full border-collapse bg-white">
        {children}
      </table>

    </div>
  );
}

export default Table;