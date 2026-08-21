import { useState } from "react";

type ImageProps = {
  src?: string;
  alt?: string;
};

function Image({
  src,
  alt,
}: ImageProps) {
  const [failed, setFailed] = useState(false);

  if (!src || failed) {
    return (
      <div
        className="
          my-6
          flex
          h-52
          items-center
          justify-center
          rounded-xl
          border
          border-dashed
          border-slate-300
          bg-slate-50
          text-slate-400
        "
      >
        Image unavailable
      </div>
    );
  }

  return (
    <img
      src={src}
      alt={alt ?? "Image"}
      loading="lazy"
      onError={() => setFailed(true)}
      className="
        my-6
        w-full
        rounded-xl
        border
        border-slate-200
        shadow-sm
      "
    />
  );
}

export default Image;