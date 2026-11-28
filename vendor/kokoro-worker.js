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
self.onmessage = async (e) => {
  const m = e.data || {};
  if (m.type === "load") { load().catch(() => {}); return; }
  if (m.type === "say") {
    try {
      const t = tts || await load();
      const t0 = performance.now();
      const audio = await t.generate(m.text, { voice: m.voice || "af_heart", speed: m.speed || 1 });
      send({ type: "audio", id: m.id, blob: audio.toBlob(), ms: performance.now() - t0, secs: audio.audio.length / audio.sampling_rate });
    } catch (err) { send({ type: "audio", id: m.id, error: String(err && err.message || err) }); }
  }
};
