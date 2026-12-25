import { useEffect, useRef, type ReactNode } from "react";
import { colors, family } from "../data";

const SIZE = 64;
const DARK = [34, 36, 43];
const lights = family.map((app) => [1, 3, 5].map((i) => parseInt(colors[app.name].pale.slice(i, i + 2), 16)));

/** A wall of dark windows, one color for every app. The pointer turns on the light in them, and a click sends it out to all sides. */
export default function Field({ children }: { children: ReactNode }) {
  const place = useRef<HTMLElement>(null);
  const canvas = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const section = place.current!, board = canvas.current!, pen = board.getContext("2d")!;
    const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    let columns = 0, rows = 0, light = new Float32Array(0), waves: { x: number; y: number; start: number }[] = [], frame = 0, seen = false, last = 0, next = 0;

    const draw = () => {
      pen.clearRect(0, 0, board.width, board.height);
      const k = board.width / section.clientWidth, side = section.clientWidth / columns;
      for (let i = 0; i < light.length; i++) {
        const x = (i % columns) * side, y = Math.floor(i / columns) * side, on = light[i];
        const color = lights[(i * 7 + Math.floor(i / columns) * 4) % lights.length];
        pen.fillStyle = `rgb(${DARK.map((dark, c) => dark + (color[c] - dark) * on).join(" ")})`;
        pen.beginPath();
        pen.roundRect((x + 5) * k, (y + 5) * k, (side - 10) * k, (side - 10) * k, 10 * k);
        pen.fill();
      }
    };
    const fit = () => {
      const k = Math.min(window.devicePixelRatio, 2);
      columns = Math.max(6, Math.round(section.clientWidth / SIZE));
      rows = Math.ceil(section.clientHeight / (section.clientWidth / columns));
      board.width = section.clientWidth * k; board.height = section.clientHeight * k;
      light = new Float32Array(columns * rows);
      if (still) light.forEach((_, i) => { if ((i * 7919) % 23 === 0) light[i] = 0.35; });
      draw();
    };
    const turnOn = (x: number, y: number, much = 1) => {
      const box = section.getBoundingClientRect(), side = box.width / columns;
      const column = Math.floor((x - box.left) / side), row = Math.floor((y - box.top) / side);
      if (column >= 0 && column < columns && row >= 0 && row < rows) light[row * columns + column] = much;
      return { column, row };
    };
    const go = (now: number) => {
      const passed = Math.min(now - last, 50); last = now;
      for (let i = 0; i < light.length; i++) light[i] *= Math.exp(-passed / 900);
      for (const wave of waves) {
        const far = (now - wave.start) / 45;
        for (let i = 0; i < light.length; i++) {
          const away = Math.hypot((i % columns) - wave.x, Math.floor(i / columns) - wave.y);
          if (Math.abs(away - far) < 0.6) light[i] = Math.max(light[i], 1 - away / 26);
        }
      }
      waves = waves.filter((wave) => now - wave.start < 1300);
      if (now > next) { light[Math.floor(Math.random() * light.length)] = 0.55; next = now + 420; }
      draw();
      frame = seen ? requestAnimationFrame(go) : 0;
    };
    const move = (e: PointerEvent) => turnOn(e.clientX, e.clientY);
    const press = (e: PointerEvent) => { const { column, row } = turnOn(e.clientX, e.clientY); waves.push({ x: column, y: row, start: performance.now() }); };

    fit();
    const sizes = new ResizeObserver(fit);
    sizes.observe(section);
    const watcher = new IntersectionObserver(([entry]) => {
      seen = entry.isIntersecting && !still;
      if (seen && !frame) { last = performance.now(); frame = requestAnimationFrame(go); }
    });
    watcher.observe(section);
    if (!still) { section.addEventListener("pointermove", move); section.addEventListener("pointerdown", press); }
    return () => { cancelAnimationFrame(frame); sizes.disconnect(); watcher.disconnect(); section.removeEventListener("pointermove", move); section.removeEventListener("pointerdown", press); };
  }, []);

  return (
    <section ref={place} className="last on-color">
      <canvas ref={canvas} aria-hidden="true" />
      <div>{children}</div>
    </section>
  );
}
