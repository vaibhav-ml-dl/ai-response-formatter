import Container from "./Container";

function Navbar() {
  return (
    <header className="sticky top-0 z-50 border-b bg-white/80 backdrop-blur">
      <Container>
        <nav className="flex h-16 items-center justify-between">
          <h1 className="text-2xl font-bold text-blue-600">
            MathsPaste
          </h1>

          <div className="hidden items-center gap-8 md:flex">
            <a href="#" className="hover:text-blue-600">Home</a>
            <a href="#" className="hover:text-blue-600">Tools</a>
            <a href="#" className="hover:text-blue-600">About</a>
          </div>
        </nav>
      </Container>
    </header>
  );
}

export default Navbar;