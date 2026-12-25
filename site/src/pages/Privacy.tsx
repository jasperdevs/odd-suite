import { PageHeader } from "../components/Parts";

const parts = [
  ["This website", "It has no analytics, no cookies, and stores nothing in your browser. The font, the pictures, and the code all come from the same place as the page."],
  ["GitHub", "GitHub Pages delivers this website, so GitHub sees your IP address, like every website you open. A download comes from GitHub as well."],
  ["The apps", "None of them has an account, ads, or tracking. Apps do different things, so what each one sends and when stands with the app."],
  ["Donations", "Ko-fi and PayPal have their own rules. Nothing of theirs loads before you open their page."],
] as const;

export default function Privacy() {
  return (
    <div className="wrap">
      <PageHeader title="Privacy" picture="privacy">This website doesn't know who you are and doesn't try to find out.</PageHeader>
      <p className="quiet">Last updated: December 24, 2026</p>
      <dl className="parts">{parts.map(([title, text]) => <div key={title}><dt>{title}</dt><dd>{text}</dd></div>)}</dl>
    </div>
  );
}
