import type { ReactNode } from "react";
import { FiExternalLink } from "react-icons/fi";

type LinkProps = {
  href?: string;
  children: ReactNode;
};

function Link({
  href,
  children,
}: LinkProps) {
  if (!href) {
    return <>{children}</>;
  }

  const isExternal =
    href.startsWith("http://") ||
    href.startsWith("https://");

  return (
    <a
      href={href}
      target={isExternal ? "_blank" : undefined}
      rel={
        isExternal
          ? "noopener noreferrer"
          : undefined
      }
      className="
        inline-flex
        items-center
        gap-1
        font-medium
        text-blue-600
        underline
        underline-offset-4
        transition-colors
        hover:text-blue-800
      "
    >
      {children}

      {isExternal && (
        <FiExternalLink
          className="text-sm"
        />
      )}
    </a>
  );
}

export default Link;