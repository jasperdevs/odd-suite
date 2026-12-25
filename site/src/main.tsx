import { StrictMode } from "react";
import { createRoot, hydrateRoot } from "react-dom/client";
import { BrowserRouter } from "react-router";
import "@fontsource-variable/onest/index.css";
import "../../design/tokens.css";
import "./index.css";
import "./scenes.css";
import App from "./App";

const root = document.getElementById("root")!;
const app = (
  <StrictMode>
    <BrowserRouter basename={import.meta.env.BASE_URL}><App /></BrowserRouter>
  </StrictMode>
);

// The built pages have their text in them already. While working on the site they are empty.
if (root.firstElementChild) hydrateRoot(root, app);
else createRoot(root).render(app);
