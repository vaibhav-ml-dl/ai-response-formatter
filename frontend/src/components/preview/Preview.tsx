import {
  forwardRef,
} from "react";

import Card from "../ui/Card";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";

import { markdownRenderers } from "./renderers";

import "katex/dist/katex.min.css";

type PreviewProps = {
  content: string;
};

const Preview = forwardRef<
  HTMLDivElement,
  PreviewProps
>(
  ({ content }, ref) => {
    return (
      <Card>
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold">
              Live Preview
            </h2>

            <p className="mt-1 text-sm text-slate-500">
              Live Markdown Preview
            </p>
          </div>
        </div>

        <div
          ref={ref}
          className="
            mt-6
            h-[500px]
            overflow-auto
            rounded-xl
            border
            bg-white
            p-8
          "
        >
          {content ? (
            <ReactMarkdown
              remarkPlugins={[
                remarkGfm,
                remarkMath,
              ]}
              rehypePlugins={[
                rehypeKatex,
              ]}
              components={
                markdownRenderers
              }
            >
              {content}
            </ReactMarkdown>
          ) : (
            <div className="flex h-full items-center justify-center text-slate-500">
              Nothing to Preview
            </div>
          )}
        </div>
      </Card>
    );
  }
);

Preview.displayName = "Preview";

export default Preview;