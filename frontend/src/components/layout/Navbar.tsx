import Container from "./Container";

function Navbar() {
  return (
    <nav className="border-b">
      <Container>
        <div className="flex h-16 items-center justify-between">
          <h2 className="text-2xl font-bold">
            MathsPaste
          </h2>

          <div className="hidden gap-8 md:flex">
            <a href="#">Home</a>
            <a href="#">Tools</a>
            <a href="#">About</a>
          </div>
        </div>
      </Container>
    </nav>
  );
}

export default Navbar;