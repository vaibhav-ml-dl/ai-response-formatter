import Container from "../layout/Container";

function Hero() {
  return (
    <section className="bg-slate-50 py-16 lg:py-24">
      <Container>

        <div className="mx-auto max-w-4xl text-center">

          <span className="rounded-full bg-blue-100 px-4 py-2 text-sm font-semibold text-blue-700">
            AI Response Formatter
          </span>

          <h1 className="mt-6 text-4xl font-extrabold leading-tight text-slate-900 md:text-5xl lg:text-6xl">
            Transform AI Responses into
            <span className="block text-blue-600">
              Beautiful Documents
            </span>
          </h1>

          <p className="mx-auto mt-6 max-w-2xl text-lg leading-8 text-slate-600">
            Paste responses from ChatGPT, Gemini, Claude or DeepSeek and
            instantly convert them into clean PDF, DOCX, HTML and Markdown
            documents without losing formatting.
          </p>

          <div className="mt-10 flex flex-col items-center justify-center gap-4 sm:flex-row">

            <button
              className="rounded-xl bg-blue-600 px-8 py-4 text-lg font-semibold text-white transition hover:bg-blue-700"
            >
              Start Formatting
            </button>

            <button
              className="rounded-xl border border-slate-300 bg-white px-8 py-4 text-lg font-semibold text-slate-700 transition hover:border-blue-600 hover:text-blue-600"
            >
              Learn More
            </button>

          </div>

        </div>

      </Container>
    </section>
  );
}

export default Hero;