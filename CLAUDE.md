# CLAUDE.md — Fluent 365: make the voice partner "insanely" smart

This file is the brief for Claude Code working on this repository. Read it fully at the start of every session.

> **Notes on the real code (added 2026-12-18, read first).** Some details below were written before reading the code:
> - `index.html` is ~420 KB and holds **no** audio: pre-recorded voices are in `audio/<voice>.json` and `audio/<voice>-L3/L4/L5.json` (loaded per level). The Kokoro in-browser voice is in `vendor/`.
> - The app is built from source parts kept in Lo's project files (`content.js`, `app.js`, `shell.html`, plus `patchNN.py` scripts). In this repo, edit `index.html` directly with targeted replacements; keep the source copy in sync if you have it.
> - A Gemini Live call (`LiveTalk`, native audio, transcriptions, reconnection) **already exists** and is used for calls and the hands-free button; the old 3-step chain is only its fallback. Phase 2 improves it rather than rebuilding it.
> - Phase 1 is done (2026-12-18): `Gemini.route()/chat()/thinkFor()`, `friendSplit()` + `coachTurn()`, `deepAsk()`, status line `#brainst`. See `tests/bench.md` and `tests/check.mjs`.
> - Phase 2 is done (2026-12-18): `LiveTalk` picks the newest Live model (gemini-3.8-live), barge-in (`barge()`, echo-aware mic gate), mute button, session resumption on goAway/close (`resume()`), latency in the status line, live corrections on the fast coach model.
> - Phase 3 is done (2026-12-18): `Progress` (mistake kinds per day, sentences said, goals, conversation recaps from `Deep.reflect`), injected via `Memory.promptBlock`; goals + progress cards in `viewMemory`.
> - Phase 4 is done (2026-12-18): Google Search was REMOVED everywhere at Lo's request (code kept but off: `news = false` in `friendSplit`, `search = false` in `LiveTalk.open`); scenes `master`, `stage`, `laitier` (PEOPLE jury, labhead, dairyhr), richer `showRecap` (duration, sentences, sounds, role feedback, FR). Google Search in Live calls was tried and REMOVED at Lo's request (calls stopped working); `search = false` in `LiveTalk.open`.

## 0. Lo's PERMANENT rules for the AI friend (2026-12-19, never forget, never undo)
These apply to the text chat AND the live call (`aiTurn`, `friendSplit`, `sceneTurn`, `LiveTalk.tail`, kick texts, `Tutor.plan/block`).
1. **Spontaneous, never "programmed".** No lists of ready-made expressions in any prompt (no "Oh wow", "No way", "Haha", "dude", "man", "for real", "Let's go man", "dear", "love", "Take your time", "Small fix… Say it!", "Yes! Perfect."…). Principle instead: react with your own words, never the same expression twice in a conversation. `Fresh` remembers sentence starts and openings (current + recent conversations, `S.mem.fresh`) and tells the model not to reuse them. Replies do not always end with a question (sometimes a story, an opinion, a joke). No pre-written greeting: every opening is generated (`Fresh.angle()` gives a random *idea*, not words). Corrections are varied, never the same formula. Friend temperature ≈ 1.0 (`Gemini.gen(model, "friend")`, Live `generationConfig.temperature`). Test: 10 call openings in a row, none starts the same (Réglages > Banc de test).
2. **Very, very basic English, always.** Setting "Anglais ultra simple" (`S.simple`, ON by default) caps `Friend.level()` at 2 and replaces the level rules with `Simple.RULES()`: only the ~1000 most common words, max 10 words per sentence, mostly present and past simple, no idioms, no slang, no rare phrasal verbs, no rare words; a harder word must be explained right away with easy words; characters keep their personality but speak simply. Text chat check: `Simple.check()` against `BASIC_WORDS` (~1250 common words incl. Lo's food-science words); 2+ off-list words → `Simple.simplify()` rewrites before display. Test: the 20 messages of `tests/bench.md`, with % of off-list words (Réglages > Banc de test).
3. **Explain until Lo understands** (2026-12-20). When Lo asks to explain a word or says he did not understand, the friend must NOT continue: explain clearly with very basic words and 1-2 basic daily-life examples; if asked again, never repeat the same explanation (new simpler words, new examples); give an example when asked; continue only once Lo understands. `LOST_RX`/`lostMsg` detect it (EN+FR), `clarifyNote()` is sent (text: `ctx.clarify` in `Coach.rules`; Live: coach note), and lesson steps do not advance meanwhile (`stepTick(text)`).
4. **The call must feel alive, not scripted** (2026-12-20). Live calls use `callPrompt()` (≈1000 words written like a portrait of a person, each rule once, no CAPS rule lists) instead of the long text-chat prompt + `LiveTalk.tail`; all functions stay (memory, corrections + repeat, explanations, ultra simple English, lesson plan, goals, pronunciation, mood, games). App notes during the call ask to finish the current moment before the next step; silence nudge after 12 s. Don't grow this prompt back into a rule list.

## 1. Who you work for

- Owner: **Lo**, from Senegal. Food science student (dairy), doing a lab internship. (Personal details are kept out of this public repo on purpose.)
- **Talk to Lo in French**, simple and short. He is not a developer: no jargon, explain what changed and what he must test, in a few lines.
- He works mostly **from an Android phone** (Chrome). He tests by using the site and sending screenshots.
- His English is about A2, close to B1. He wants a partner that feels like a real, very intelligent person, not a robot.

## 2. What the project is

- The main HTML file (around 11 MB, most likely `index.html`; check with `ls -la`, a copy was once named `fluent-365.html`) is the whole app: **Fluent 365**, a 12-month English programme ("learn like a child: listen, recognise, repeat") with lessons, characters and a free AI conversation partner.
- Hosted on **GitHub Pages**: https://meeme7854-ux.github.io/fluent365/ (every push to the main branch updates the site).
- No build step, no server, no framework. Everything is in one HTML file. **Keep it that way** unless Lo agrees otherwise.
- The file is large because it **embeds pre-recorded audio as base64**. These blobs are data.

### Hard rules for editing this file
1. **Never open, print, re-type or rewrite the base64 blobs.** Do not load the whole file into context. Find code with `grep -n` / small Python scripts. Edit with exact, targeted replacements.
2. Before each commit, extract the main `<script>` and run `node --check` on it. A single syntax error breaks the whole app.
3. One small, working commit per step, with a clear message. The site must work after **every** commit (Lo uses it live).
4. Never commit or print an API key. Keys live only in the user's browser (`localStorage`).
5. Keep **both** runtime modes working:
   - **Standalone** (GitHub Pages / any https site): AI = Google Gemini with the learner's own free key (`localStorage["fluent365.gemini"]`).
   - **Inside claude.ai** (`window.claude.use` exists, `STANDALONE === false`): AI = Claude via the artifact `sample` capability, voice = `tts`, mic = `dictation`. Don't break this path.

## 3. Current architecture (search these names with grep)

| Name | Role |
|---|---|
| `CHARACTERS`, `LIVES`, `NARRATORS` | The friends (Emma, Jake, Mrs. Patel), their life stories, the guide voices |
| `Friend.level()`, `Friend.levelRules()`, `Friend.stage()`, `Friend.now()` | Learner level 1–5, relationship stage, local time |
| `Memory` (`get`, `learn`, `addPhrase`, `promptBlock`, `startConv`) | Long-term memory: facts about Lo, phrases, conversations, characters' life events |
| `aiTurn(charKey, m, history)` | **One** AI turn. Builds a big single prompt and asks for JSON with 11 fields: `reply, heard, pron, better, better_fr, words, facts, my_news, mistake, fr, emo` |
| `Cap.ai.json(prompt, opts)` | AI call. Standalone → `Gemini.json`, claude.ai → `sample` |
| `Gemini` (`models`, `call`, `discover`, `json`) | Gemini REST client. **Uses `thinkingBudget: 0`** and the "flash" family |
| `GeminiVoice` (`models`, `voices`, `style`, `wav`, `url`) | Natural voice via Gemini TTS (`responseModalities: ["AUDIO"]`), voices like Puck, Kore, Aoede… |
| `Voice.say`, `sayAI` | Speak text (Gemini TTS, else browser `speechSynthesis`) |
| `LiveSR` | Hands-free listening with the browser `webkitSpeechRecognition` |
| `openChat(container, charKey, m)` | Chat + "Mode discussion (mains libres)" overlay (`#golive`, `#liveov`, `#orb`, `#lstate`) |
| `viewTalk()`, `geminiSetupHtml()`, `bindGeminiSetup()` | "Parler" page and the Gemini key setup card |

### Why it is not smart enough today (the diagnosis)
1. **Reasoning is switched off**: `thinkingBudget: 0` + quick models → fast but shallow answers.
2. **One call does 11 jobs** (chat + correction + translation + pronunciation + memory + emotion…). The conversation quality is diluted.
3. **The "call" is a slow 3-step chain**: browser speech-to-text → Gemini text → Gemini TTS. The AI never hears Lo's real voice; recognition mistakes confuse it; latency is several seconds or more.
4. **Memory stores facts, not progress**: no conversation summaries, no tracking of recurring mistakes, no goals.

### Lessons already learned (from a separate prototype, do not repeat these bugs)
- Never persist "model blocked" flags forever: a few transient errors (429 / 503) once blocked every model and the app stopped answering. Use short in-memory cooldowns; persist only clear refusals (404, "limit: 0") for a few hours; if every model is blocked, ignore the blocks and retry.
- On Lo's free key, **Gemini Pro was refused** and the **TTS can be slow (10–20 s) or rate-limited**. Wait long enough for TTS (≈40 s) before falling back, and tell the user which voice is used.
- Retry once on 5xx (Google overloaded) before switching model.
- After the AI speaks with `speechSynthesis`, **wait until `speechSynthesis.speaking` is false + ~400 ms** before listening again, or the mic hears the AI itself.
- The mic is **blocked on `content://` / `file://`** pages. It works only on https (GitHub Pages is fine).
- Showing a tiny status line ("Brain: Gemini Flash (4s) · human voice") helped a lot to debug from screenshots. Keep a discreet one in the call screen.

## 4. The plan — 4 phases

Do the phases **in order**. At the end of each phase: commit, push, then tell Lo in French what to test (3–5 bullet points max) and wait for his screenshots/feedback before the next phase.

### Phase 1 — A much stronger brain (text pipeline)
Goal: answers that feel thoughtful, witty and truly intelligent, without becoming slow.

1. **Model routing with fallbacks** (standalone):
   - Discover available models with `GET models?pageSize=200` and keep those supporting `generateContent`.
   - Preference order: best "pro" model available → best "flash" → "flash-lite". Never hard-code a single name; Google renames models often.
   - Cooldowns as described in "Lessons learned".
2. **Turn reasoning on**: `thinkingConfig.thinkingBudget` ≈ 512–1024 for flash, higher for pro. If a model rejects the setting (400), retry without it.
3. **Split "the friend" and "the teacher"** (biggest quality gain):
   - `friendTurn()`: only produces what the character says. Uses `systemInstruction` (character + life + memory + level rules + recasting rules) and real multi-turn `contents` (user/model turns), plain text output, temperature ≈ 0.9.
   - `coachTurn()`: runs **in parallel / just after**, on a cheap fast model, and returns the JSON fields (`heard, pron, better, better_fr, words, facts, my_news, mistake, fr, emo`).
   - The UI shows and speaks the reply as soon as `friendTurn` returns; correction notes appear when `coachTurn` returns. Keep the existing return shape of `aiTurn` (or adapt `openChat` carefully) so nothing else breaks.
   - In claude.ai mode, keep using `sample` (it can also be split into two calls).
4. **Deep mode**: if Lo asks a real question (science, dairy, careers, news, how something works), the friend answers properly and accurately in simple English (allow a bigger thinking budget for that turn).
5. **Keep all the good existing rules**: never French, recast instead of explaining grammar, help when stuck, make Lo talk more than the AI, sound human, speech-recognition errors → answer what he meant.

Done when: on 20 test messages (see §5), replies are clearly more relevant and natural than before, median text reply < 6 s on Lo's phone, and no regression in lessons.

### Phase 2 — A real phone call (Gemini Live API, native audio)
Goal: a call that feels like talking to a person: human voice in about a second, Lo can interrupt, the AI hears his real pronunciation and tone.

1. **Read the current official docs first** (https://ai.google.dev/gemini-api/docs/live and the "Live API" reference). Message formats and model names change; verify everything below.
2. Connect from the browser with a WebSocket to the Gemini Live endpoint (`BidiGenerateContent`) using the learner's key. Pick the model by discovery (models whose `supportedGenerationMethods` include `bidiGenerateContent`; native-audio models such as `gemini-2.5-flash-native-audio-preview-…` or newer).
3. Setup message: model, `responseModalities: ["AUDIO"]`, the character's voice (`speechConfig.voiceConfig.prebuiltVoiceConfig.voiceName`), the full character `systemInstruction` (same content as `friendTurn`, plus: "this is a live voice call, keep turns short"), and **input + output audio transcription** enabled.
4. Audio in: `getUserMedia` → AudioWorklet → 16 kHz mono PCM16 → base64 chunks sent as realtime input. Audio out: 24 kHz PCM16 chunks → play gaplessly with Web Audio. Handle **interruption** (when the server says the model was interrupted, stop playback immediately and clear the queue).
5. Use the **transcriptions** to: show live captions in the call overlay, feed `coachTurn` after each user turn (corrections shown discreetly during/after the call), and save the conversation to `Memory`.
6. Pronunciation: because the model hears real audio, ask it (in the system instruction) to notice clearly mispronounced words and occasionally give a one-line tip in the conversation, kindly.
7. Session limits: handle reconnection / session resumption and context compression if the docs offer them, so a call can last 15–30 minutes.
8. **Fallback**: if Live is unavailable (no key access, quota, unsupported browser), automatically use the existing pipeline (LiveSR → friendTurn → TTS/speechSynthesis) with all "Lessons learned" fixes. Show which mode is active in the small status line.
9. UI: keep the existing call overlay (avatar, orb, state text, "Terminer la discussion"). Add a mute button. The orb reacts to who is speaking.

Done when: on Lo's Android Chrome (GitHub Pages), a call starts in < 3 s, replies start in ≈1–2 s, interrupting works, captions appear, and the fallback works when Live fails.

### Phase 3 — Memory that makes him progress
1. **End-of-call summary**: after each conversation, one cheap call summarises it (topics, what Lo shared, new words, mistakes) into `Memory` (keep the last ~30 summaries, compact older ones).
2. **Learner model**: count recurring mistake types from `coachTurn.mistake` (past tense, a/an, missing "to", plural s, missing "am/is/are", word order, pronunciation of specific words). Keep the top 5.
3. Inject into the friend's system instruction: last summaries (short), top mistakes ("naturally create chances for Lo to use the past tense, recast gently"), words in progress (use them again so he hears them), Lo's goals.
4. **Goals** Lo can set in French in a simple settings card (e.g. "entretien pour un master en France", "présenter mon stage au labo"). The friends help him prepare naturally.

Done when: in a new call, the character naturally refers to the previous conversation and Lo's recurring mistakes decrease over a week (show a simple progress line).

### Phase 4 — Super-powers
1. **Real-world knowledge**: in text mode, enable Gemini grounding with Google Search (`tools: [{ google_search: {} }]`) only when the topic needs current facts (football results, news). Check quota on the free tier; fail gracefully.
2. **Role-plays** (selectable in "Parler"): master's admission interview (dairy science, France), presenting his internship (fermentation of pearl millet bran to make a functional ingredient), airport, restaurant, doctor, job interview in a dairy company. The character plays the role, then gives friendly feedback at the end.
3. **Post-call report** (French + English): 3 phrases to keep (tap to hear, add to review), 2 sounds to work on, one encouragement, call length and number of sentences he said.
4. Nice to have: daily streak, gentle reminder text, "replay my best sentences".

## 5. Quality and testing

- Create `tests/bench.md` with 20 realistic learner messages and the expected behaviour, e.g.:
  - "Yesterday I play football with my friend and I scored two." → recast past tense, react to the goals, ask a follow-up.
  - "I ferment the son de mil at the lab" → gives "millet bran", reacts with real interest/knowledge.
  - "He's a engineer of statistics" → recast "an engineer / a statistician".
  - "c'est quoi la différence entre yogurt et kefir?" (French) → answers in simple English, gives the English sentence he wanted.
  - Noise/garbage recognition ("Oklahoma weather blue") → asks kindly to repeat, no long joke.
  - "What is the best master in dairy science in France?" → deep, accurate, simple answer.
- Write a tiny Node script `tests/check.mjs` that extracts the main script from `index.html` and runs a syntax check; run it before every commit.
- Measure and display latency (thinking time, voice time) in the discreet status line.
- Manual checklist for Lo after each phase (in French, max 5 items), always tested on **Android Chrome via GitHub Pages**.

## 6. Limits to explain honestly to Lo when relevant
- Everything depends on Google's **free quotas**, which can change; some models (Pro, TTS, Live) may be refused on his key. The app must degrade gracefully and say so.
- Live/native-audio models are often **preview** models: names and behaviour can change.
- On the free tier, Google may use the conversations to improve its products: remind him not to say private things.
- The mic needs **Chrome + https**.

## 7. How to start a session
1. `git pull`, read this file, check `git log` for what was already done.
2. Say to Lo (in French) which phase/step you are doing.
3. Work in small commits, check syntax, push.
4. Tell Lo exactly what to test, then wait for his feedback.
