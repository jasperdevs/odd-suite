import { Link } from "react-router";
import { PageHeader } from "../components/Parts";

export default function NotFound() {
  return <div className="wrap"><PageHeader title="404" picture="missing" action={<Link to="/" className="button">Back to home</Link>}>This page doesn't exist.</PageHeader></div>;
}
