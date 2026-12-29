import fragment from "./cloud.glsl";

const VERTEX = "#version 300 es\nin vec2 p;void main(){gl_Position=vec4(p,0,1);}";

export const CLOUDS = ["happy", "think", "worried", "sleep"] as const;
export type CloudName = (typeof CLOUDS)[number];
/** Seconds one loop takes. */
export const LOOP: Record<CloudName, number> = { happy: 1.8, think: 3.6, worried: 3, sleep: 3.6 };

export interface Touch {
  /** Pointer in canvas pixels, from the bottom left. */
  x: number;
  y: number;
  /** Where the cloud turns to, -1 to 1 each way. */
  lookX: number;
  lookY: number;
  press: number;
  wobble: number;
}

const NO_TOUCH: Touch = { x: 0, y: 0, lookX: 0, lookY: 0, press: 0, wobble: 0 };

/** The cloud as a 3D shape, drawn by a shader. Null when the browser has no WebGL 2. */
export function makeCloud(size: number) {
  const canvas = document.createElement("canvas");
  canvas.width = canvas.height = size;
  const gl = canvas.getContext("webgl2", { alpha: true, premultipliedAlpha: true, preserveDrawingBuffer: true });
  if (!gl) return null;
  const program = gl.createProgram();
  for (const [type, source] of [[gl.VERTEX_SHADER, VERTEX], [gl.FRAGMENT_SHADER, fragment]] as const) {
    const shader = gl.createShader(type)!;
    gl.shaderSource(shader, source);
    gl.compileShader(shader);
    if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(shader) ?? "shader");
    gl.attachShader(program, shader);
  }
  gl.linkProgram(program);
  gl.useProgram(program);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const corner = gl.getAttribLocation(program, "p");
  gl.enableVertexAttribArray(corner);
  gl.vertexAttribPointer(corner, 2, gl.FLOAT, false, 0, 0);
  const at = (name: string) => gl.getUniformLocation(program, name);
  const [phaseAt, moodAt, pointerAt, lookAt, pressAt, wobbleAt] = ["phase", "mood", "pointer", "look", "press", "wobble"].map(at);
  gl.uniform2f(at("size"), size, size);
  gl.viewport(0, 0, size, size);

  return {
    canvas,
    draw(name: CloudName, phase: number, touch: Touch = NO_TOUCH): void {
      gl.clearColor(0, 0, 0, 0);
      gl.clear(gl.COLOR_BUFFER_BIT);
      gl.uniform1f(phaseAt!, phase);
      gl.uniform1i(moodAt!, CLOUDS.indexOf(name));
      gl.uniform2f(pointerAt!, touch.x, touch.y);
      gl.uniform2f(lookAt!, touch.lookX, touch.lookY);
      gl.uniform1f(pressAt!, touch.press);
      gl.uniform1f(wobbleAt!, touch.wobble);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    },
  };
}
