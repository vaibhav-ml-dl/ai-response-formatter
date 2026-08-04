import Navbar from "../../components/layout/Navbar";
import Footer from "../../components/layout/Footer";
import Container from "../../components/layout/Container";

import PasteBox from "../../components/editor/PasteBox";
import Preview from "../../components/preview/Preview";
import ExportButtons from "../../components/export/ExportButtons";

function Home() {
  return (
    <>
      <Navbar />

      <Container>
        <main className="py-10">
          <div className="grid grid-cols-1 gap-8 lg:grid-cols-2">
            <PasteBox />
            <Preview />
          </div>

          <div className="mt-10">
            <ExportButtons />
          </div>
        </main>
      </Container>

      <Footer />
    </>
  );
}

export default Home;