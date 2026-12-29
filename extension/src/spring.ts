export interface Spring {
  value: number;
  speed: number;
}

/** One step of a damped spring towards target. */
export function spring(s: Spring, target: number, stiffness: number, damping: number, dt: number): void {
  s.speed += (stiffness * (target - s.value) - damping * s.speed) * dt;
  s.value += s.speed * dt;
}
