import { renderToString } from "react-dom/server";
import { StaticRouter } from "react-router";
import App from "./App";
import { address, family, pages } from "./data";

export { address, family, pages };
export const render = (path: string) => renderToString(
  <StaticRouter basename={import.meta.env.BASE_URL} location={import.meta.env.BASE_URL.replace(/\/$/, "") + path}><App /></StaticRouter>
);
