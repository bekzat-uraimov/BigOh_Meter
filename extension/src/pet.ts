import { LOOP, makeCloud, type CloudName, type Touch } from "./cloud";
import { spring, type Spring } from "./spring";

const SIZE = 280;
/** Keep the live cloud this long after the pointer leaves, so the wobble can finish. */
const LINGER_MS = 1200;
const MAX_STEP = 1 / 30;
/** Then the cloud holds still. A picture that moves forever keeps the computer busy forever. */
const LOOPS = 2;

/**
 * The cloud in the panel. It plays a ready-made animation, and becomes a live 3D cloud only
 * while the pointer is on it: it looks at the pointer, dents where it is pressed, and wobbles
 * when let go. While code is being timed it stays a ready-made animation.
 */
export class Pet {
  readonly element = document.createElement("span");
  private image = document.createElement("img");
  private still = document.createElement("source");
  private name: CloudName = "sleep";
  private live: ReturnType<typeof makeCloud> | undefined;
  private calm = matchMedia("(prefers-reduced-motion: reduce)");
  private busy = false;
  private frame = 0;
  private last = 0;
  private leaveAt = Infinity;
  private settling: ReturnType<typeof setTimeout> | undefined;
  private pointer = { x: 0.5, y: 0.5, inside: false, down: false };
  private look = [{ value: 0, speed: 0 }, { value: 0, speed: 0 }] as const;
  private press: Spring = { value: 0, speed: 0 };
  private wobble: Spring = { value: 0, speed: 0 };

  constructor(private folder: string) {
    this.element.className = "pet";
    this.image.alt = "";
    this.image.draggable = false;
    this.still.media = "(prefers-reduced-motion: reduce)";
    const picture = document.createElement("picture");
    picture.append(this.still, this.image);
    this.element.append(picture);

    const move = (e: PointerEvent) => {
      const box = this.element.getBoundingClientRect();
      this.pointer.x = (e.clientX - box.left) / box.width;
      this.pointer.y = (e.clientY - box.top) / box.height;
    };
    this.element.addEventListener("pointerenter", (e) => {
      move(e);
      this.pointer.inside = true;
      this.wake();
    });
    this.element.addEventListener("pointermove", move);
    this.element.addEventListener("pointerdown", (e) => {
      move(e);
      this.element.setPointerCapture(e.pointerId);
      this.pointer.down = true;
      this.wobble.speed -= 0.6;
      this.element.classList.add("pressed");
      this.wake();
    });
    const release = () => {
      if (this.pointer.down) this.wobble.speed += 3.4 * Math.max(0.3, this.press.value);
      this.pointer.down = false;
      this.element.classList.remove("pressed");
    };
    this.element.addEventListener("pointerup", release);
    this.element.addEventListener("pointercancel", release);
    this.element.addEventListener("pointerleave", () => {
      this.pointer.inside = false;
      this.leaveAt = performance.now() + LINGER_MS;
    });
  }

  show(name: CloudName, busy: boolean): void {
    this.busy = busy;
    if (busy) this.rest();
    clearTimeout(this.settling);
    // While measuring it moves until the result is there, which takes seconds.
    if (!busy) this.settling = setTimeout(() => this.settle(), LOOPS * LOOP[name] * 1000);
    // Setting the same address again would restart the animation.
    if (this.image.src && this.name === name) return;
    this.name = name;
    this.still.srcset = `${this.folder}${name}-still.webp`;
    this.image.src = `${this.folder}${name}.webp`;
  }

  /** Stop moving, for example when the panel is hidden. */
  settle(): void {
    clearTimeout(this.settling);
    this.image.src = `${this.folder}${this.name}-still.webp`;
  }

  private wake(): void {
    this.leaveAt = Infinity;
    if (this.busy || this.calm.matches || this.frame) return;
    if (this.live === undefined) {
      try {
        this.live = makeCloud(SIZE);
      } catch {
        this.live = null; // The picture still gets squeezed by CSS.
      }
      if (this.live) this.element.append(this.live.canvas);
    }
    if (!this.live) return;
    this.last = performance.now();
    this.frame = requestAnimationFrame((now) => this.tick(now));
  }

  private rest(): void {
    cancelAnimationFrame(this.frame);
    this.frame = 0;
    this.element.classList.remove("live");
  }

  private tick(now: number): void {
    if (now > this.leaveAt && !this.pointer.down) {
      this.rest();
      return;
    }
    const dt = Math.min(MAX_STEP, (now - this.last) / 1000);
    this.last = now;
    const { x, y, inside, down } = this.pointer;
    const toward = (v: number) => (inside || down ? Math.max(-1, Math.min(1, v * 2 - 1)) : 0);
    // Two small steps per frame keep the stiff springs steady.
    for (let i = 0; i < 2; i++) {
      spring(this.look[0], toward(x), 90, 15, dt / 2);
      spring(this.look[1], toward(y), 90, 15, dt / 2);
      spring(this.press, down ? 1 : 0, 520, 34, dt / 2);
      spring(this.wobble, 0, 420, 7, dt / 2);
    }
    const touch: Touch = {
      x: x * SIZE, y: (1 - y) * SIZE,
      lookX: this.look[0].value, lookY: -this.look[1].value,
      press: Math.max(0, this.press.value), wobble: Math.max(-0.2, Math.min(0.25, this.wobble.value)),
    };
    this.live!.draw(this.name, (now / 1000 / LOOP[this.name]) % 1, touch);
    this.element.classList.add("live");
    this.frame = requestAnimationFrame((next) => this.tick(next));
  }
}
