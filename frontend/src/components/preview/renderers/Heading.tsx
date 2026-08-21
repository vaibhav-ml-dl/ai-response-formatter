import type { ReactNode } from "react";

type HeadingProps = {
  level: 1 | 2 | 3 | 4 | 5 | 6;
  children: ReactNode;
};

function Heading({
  level,
  children,
}: HeadingProps) {
  const id =
    typeof children === "string"
      ? children
          .toLowerCase()
          .replace(/[^\w\s-]/g, "")
          .replace(/\s+/g, "-")
      : undefined;

  switch (level) {
    case 1:
      return (
        <h1
          id={id}
          className="mt-8 mb-6 border-b border-slate-200 pb-3 text-4xl font-extrabold text-slate-900"
        >
          {children}
        </h1>
      );

    case 2:
      return (
        <h2
          id={id}
          className="mt-8 mb-5 border-b border-slate-200 pb-2 text-3xl font-bold text-slate-900"
        >
          {children}
        </h2>
      );

    case 3:
      return (
        <h3
          id={id}
          className="mt-7 mb-4 text-2xl font-bold text-slate-900"
        >
          {children}
        </h3>
      );

    case 4:
      return (
        <h4
          id={id}
          className="mt-6 mb-3 text-xl font-semibold text-slate-800"
        >
          {children}
        </h4>
      );

    case 5:
      return (
        <h5
          id={id}
          className="mt-5 mb-3 text-lg font-semibold text-slate-800"
        >
          {children}
        </h5>
      );

    case 6:
      return (
        <h6
          id={id}
          className="mt-4 mb-2 text-base font-semibold uppercase tracking-wide text-slate-600"
        >
          {children}
        </h6>
      );

    default:
      return <>{children}</>;
  }
}

export default Heading;