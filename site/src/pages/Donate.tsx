import { PageHeader } from "../components/Parts";

const ways = [
  { name: "Ko-fi", text: "Buy me a coffee.", url: "https://ko-fi.com/T6T71X9ZAM", button: "Open Ko-fi" },
  { name: "PayPal", text: "Send a one-time donation.", url: "https://www.paypal.com/paypalme/9KGFX", button: "Open PayPal" },
  { name: "A star on GitHub", text: "Costs nothing and helps others find the apps.", url: "https://github.com/jasperdevs/odd-suite", button: "Open GitHub" },
];

export default function Donate() {
  return (
    <div className="wrap">
      <PageHeader title="Donate" picture="donate">The apps are free, and donations help keep them that way.</PageHeader>
      <ul className="rows">
        {ways.map((way) => (
          <li key={way.url}>
            <div><h2>{way.name}</h2><p>{way.text}</p></div>
            <a className="button" href={way.url}>{way.button}</a>
          </li>
        ))}
      </ul>
    </div>
  );
}
