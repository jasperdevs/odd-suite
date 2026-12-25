import { Route, Routes } from "react-router";
import Layout from "./components/Layout";
import Design from "./pages/Design";
import Donate from "./pages/Donate";
import Downloads from "./pages/Downloads";
import Font from "./pages/Font";
import Home from "./pages/Home";
import NotFound from "./pages/NotFound";
import Privacy from "./pages/Privacy";

export default function App() {
  return (
    <Routes>
      <Route element={<Layout />}>
        <Route path="/" element={<Home />} />
        <Route path="/downloads" element={<Downloads />} />
        <Route path="/design" element={<Design />} />
        <Route path="/font" element={<Font />} />
        <Route path="/donate" element={<Donate />} />
        <Route path="/privacy" element={<Privacy />} />
        <Route path="*" element={<NotFound />} />
      </Route>
    </Routes>
  );
}
