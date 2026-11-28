// Voix Kokoro calculée dans le téléphone (gratuite, illimitée, hors quota Google)
import { KokoroTTS } from "./kokoro.web.js";
let tts = null, loading = null;
const send = (m) => self.postMessage(m);
function load() {
  if (!loading) loading = KokoroTTS.from_pretrained("onnx-community/Kokoro-82M-v1.0-ONNX", {
    dtype: "q8", device: "wasm",
    progress_callback: (p) => { if (p && p.status === "progress" && p.total) send({ type: "progress", file: p.file, loaded: p.loaded, total: p.total }); }
  }).then((t) => { tts = t; send({ type: "ready" }); return t; })
    .catch((e) => { loading = null; send({ type: "error", error: String(e && e.message || e) }); throw e; });
  return loading;
}
const q = []; let busy = false;
async function pump() {
  if (busy) return; busy = true;
  while (q.length) {
    const m = q.shift();
    try {
      const t = tts || await load();
      const t0 = performance.now();
      const audio = await t.generate(m.text, { voice: m.voice || "af_heart", speed: m.speed || 1 });
      send({ type: "audio", id: m.id, blob: audio.toBlob(), ms: performance.now() - t0, secs: audio.audio.length / audio.sampling_rate });
    } catch (err) { send({ type: "audio", id: m.id, error: String(err && err.message || err) }); }
  }
  busy = false;
}
self.onmessage = (e) => {
  const m = e.data || {};
  if (m.type === "load") { load().catch(() => {}); return; }
  if (m.type === "bump") { const i = q.findIndex(x => x.id === m.id); if (i > 0) { const [x] = q.splice(i, 1); x.urgent = true; const j = q.findIndex(y => !y.urgent); q.splice(j < 0 ? q.length : j, 0, x); } return; }
  if (m.type === "say") {
    if (m.urgent) { const j = q.findIndex(y => !y.urgent); q.splice(j < 0 ? q.length : j, 0, m); } else q.push(m);
    pump();
  }
};
