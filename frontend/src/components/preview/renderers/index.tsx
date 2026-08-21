import Heading from "./Heading";
import CodeBlock from "./CodeBlock";
import InlineCode from "./InlineCode";
import MarkdownTable from "./MarkdownTable";
import BlockQuote from "./BlockQuote";
import Link from "./Link";
import Image from "./Image";

export const markdownRenderers = {
  h1: ({ children }: any) => (
    <Heading level={1}>
      {children}
    </Heading>
  ),

  h2: ({ children }: any) => (
    <Heading level={2}>
      {children}
    </Heading>
  ),

  h3: ({ children }: any) => (
    <Heading level={3}>
      {children}
    </Heading>
  ),

  h4: ({ children }: any) => (
    <Heading level={4}>
      {children}
    </Heading>
  ),

  h5: ({ children }: any) => (
    <Heading level={5}>
      {children}
    </Heading>
  ),

  h6: ({ children }: any) => (
    <Heading level={6}>
      {children}
    </Heading>
  ),

  code: ({ className, children }: any) => {
    const match = /language-(\w+)/.exec(className || "");

    if (!match) {
      return (
        <InlineCode>
          {children}
        </InlineCode>
      );
    }

    return (
      <CodeBlock
        language={match[1]}
        code={String(children).replace(/\n$/, "")}
      />
    );
  },

  table: ({ children }: any) => (
    <MarkdownTable>
      {children}
    </MarkdownTable>
  ),

  thead: ({ children }: any) => (
    <thead className="bg-slate-100">
      {children}
    </thead>
  ),

  th: ({ children }: any) => (
    <th className="border border-slate-300 px-4 py-2 text-left font-semibold">
      {children}
    </th>
  ),

  td: ({ children }: any) => (
    <td className="border border-slate-300 px-4 py-2">
      {children}
    </td>
  ),

  blockquote: ({ children }: any) => (
    <BlockQuote>
      {children}
    </BlockQuote>
  ),

  ul: ({ children }: any) => (
    <ul className="my-4 list-disc pl-6">
      {children}
    </ul>
  ),

  ol: ({ children }: any) => (
    <ol className="my-4 list-decimal pl-6">
      {children}
    </ol>
  ),

  p: ({ children }: any) => (
    <p className="my-4 leading-8 text-slate-700">
      {children}
    </p>
  ),

  a: ({ href, children }: any) => (
    <Link href={href}>
      {children}
    </Link>
  ),

  img: ({ src, alt }: any) => (
    <Image
      src={src}
      alt={alt}
    />
  ),
};