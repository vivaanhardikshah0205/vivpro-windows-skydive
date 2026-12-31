<p align="center">
  <img src="assets/vivpro-blue-banner.png" alt="Vivpro — voice-powered desktop assistant" width="100%">
</p>

<h1 align="center">Say it. See it. Stay in control.</h1>

<p align="center">
  A voice-first assistant for your Windows desktop.<br>
  Open apps, work with on-screen controls, and get visual guidance—all from one glass bar.
</p>

<p align="center">
  <a href="#quick-start">Get started</a> ·
  <a href="#using-it">Explore features</a> ·
  <a href="#privacy">Privacy</a> ·
  <a href="#project-layout">Project layout</a>
</p>

<p align="center">
  <a href="#install-from-powershell-or-windows-terminal"><img src="https://img.shields.io/badge/Windows-10%20%7C%2011-0078D4?style=for-the-badge&logo=windows&logoColor=white" alt="Windows 10 and 11 — jump to install"></a>
  <a href="#quick-start"><img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12 — requirements"></a>
  <a href="#cloud-models-bring-your-own-key"><img src="https://img.shields.io/badge/AI-Local%20%2B%20Cloud-6957D5?style=for-the-badge" alt="Local and optional cloud AI"></a>
  <a href="#license"><img src="https://img.shields.io/badge/License-View%20terms-263B5A?style=for-the-badge&logo=readthedocs&logoColor=white" alt="View license terms"></a>
</p>

<p align="center">
  <a href="#install-from-powershell-or-windows-terminal"><img src="https://img.shields.io/badge/%E2%96%B6%20GET%20VIVPRO-ONE--COMMAND%20INSTALL-00B8D9?style=for-the-badge&labelColor=073B75" alt="Get Vivpro — jump to one-command install"></a>
</p>

Vivpro listens from a small floating bar and turns everyday language into desktop actions. Ask it to open a program, click or
type, move a window, answer a question, or highlight where to click. Its own cursor shows what it is doing.

Everyday commands run with a local model on your computer. For more involved work, connect your own key for Claude, OpenAI,
Gemini, or an OpenAI-compatible server. Vivpro is an independent project and is not affiliated with OpenAI, Anthropic, Google,
or Microsoft.

| 🎙️ **Speak naturally** | ✨ **See what it does** | 🛡️ **Stay in control** |
|---|---|---|
| Open apps, move windows, and get answers with voice commands. | Follow Vivpro's cursor and see visual pointers over real controls. | Actions that need approval ask first; stop Vivpro instantly whenever you choose. |

| ✋ **Hand cursor** | 🎨 **Draws and plays** | 🧠 **Remembers** |
|---|---|---|
| Move, click, drag, and scroll with your hand in front of the camera. A built-in lesson shows you how. | Say "draw a house" and watch it draw in Paint, or let it play the dino game. | Keeps the conversation going, remembers what you tell it, and sets timers and reminders. |

| 🎧 **Listens carefully** | 🗂️ **Knows your tabs** | 💡 **What can I say?** |
|---|---|---|
| A second, better speech model checks what you said, so accents and quiet voices come through. It knows its own voice from yours. | Close, open, and switch browser tabs by number or by name, in English or simple Hinglish. | A friendly window full of ideas. Say one of the sentences or just click it. |

<p align="center">
  <img src="assets/what-can-i-say.png" alt="The window What can I say, with sentences to say or click" width="80%">
</p>

## Quick start

> **Requirements:** Windows 10 or 11 (64-bit), Python 3.12 (64-bit), an AVX2 processor, about 8 GB of memory, 5 GB of free
> disk space (6 GB with all models), and a microphone.

Vivpro is built for Windows 10 and Windows 11.

### Install from PowerShell or Windows Terminal

Paste this into PowerShell or a PowerShell tab in Windows Terminal. It downloads the installer from this repository and runs
it:

```powershell
$downloadUrl = 'https://raw.githubusercontent.com/vivaanhardikshah0205/vivpro-windows-skydive/main/Vivpro-Setup.bat'
$installer = Join-Path $env:TEMP 'Vivpro-Setup.bat'
Invoke-WebRequest -Uri $downloadUrl -OutFile $installer -ErrorAction Stop
& $installer
```

### One-file setup

Download **`Vivpro-Setup.bat`** and double-click it. It installs Python 3.12 if it is missing,
unpacks Vivpro into `%USERPROFILE%\Vivpro`, downloads the packages and the AI models, tests everything, puts an icon on the
desktop and starts Vivpro. Windows may warn about a file from the internet: choose "More info", then "Run anyway".

### From an extracted Vivpro folder

If Vivpro's program files are already unpacked, run setup from that folder:

1. Double-click **`setup.bat`**. It builds a private Python environment, installs the packages, checks the processor and the
   graphics chip, downloads the models (1.7 GB), writes the default settings and tests everything.
2. Double-click **`Vivpro.bat`**. The first start opens a short setup: microphone, optional cloud key, shortcuts.
3. Vivpro listens as soon as the bar is there. Just say:

```text
Vivpro, open Notepad and type hello.
Vivpro, show me where to click to save.
Vivpro, make the bar cyan with 70% opacity.
Vivpro, turn on the hand cursor.
Vivpro, draw a cat, a dog and a tree.
```

The first setup includes the model downloads. Setup can be started again at any time. It skips what is done and resumes broken
downloads.

<details>
<summary><strong>Setup and launch options</strong></summary>

| Command | What it does |
|---|---|
| `setup.bat minimal` | Smallest set of models (0.6 GB): commands and voice, no picture model |
| `setup.bat standard` | The default (2.2 GB): better local model, voice, picture model |
| `setup.bat full` | Everything (3.4 GB): both local models, natural Kokoro voice, both picture models |
| `setup.bat --no-models` | Skip the downloads |
| `setup.bat --recreate` | Build the Python environment again |
| `setup.bat --shortcut` | Put a Vivpro shortcut on the desktop |
| `setup.bat --dry-run` | Show the steps, change nothing |
| `Vivpro.bat --doctor` | Check this installation and print a report without private data |
| `Vivpro.bat --console` | Start with a console window, to see messages |
| `Vivpro.bat --no-voice` | Start without microphone and voice, for a look at the settings |
| `Vivpro.bat --no-input` | Watch-only: never touch the mouse or keyboard |
| `Vivpro.bat --reset-onboarding` | Show the first-run setup again |
| `Vivpro.bat --quit` | Close the running Vivpro |

</details>

## Using it

**The bar.** Drag it anywhere; near the top centre or a top corner it snaps into place. The badge shows who is working:
`LOCAL FAST` (your computer) or `API THINK` (your cloud model). Click the badge to choose Auto, only local, or only cloud.
The waveform moves while you speak, the bar shows what it heard, and the border glows while it acts. There is no field to type
into.

**Talking to it.** Say "Vivpro" once: "Vivpro, open Notepad". Then just keep talking, without the name, until you say "stop".
There is no button to press.

<p align="center">
  <img src="assets/talking.svg" alt="Say Vivpro once, then just talk until you say stop" width="90%">
</p>

- *What it reacts to.* Its name wakes it up. From then on every sentence counts, until you say "stop" or "goodbye".
  Before that everything is ignored, except "stop". If you want clear requests to count without the name too, switch off
  "Only when I say Vivpro" in Settings, Voice.
- *While it works* you can go on: the next request waits its turn. "No, ..." or "actually ..." replaces what it is doing, and
  "stop" ends everything.
- *Many things at once.* "Open Notepad and type hello, then draw a house, then set a timer for five minutes." It does them one
  after the other.
- *Again.* "Do that again" repeats the last request.
- *When it is not sure.* If no program has the name it heard, it asks "Did you mean Calculator?", and you say "yes".
- *Answers* are spoken. You can interrupt them by speaking. "Be quiet" ends an answer, "mute yourself" switches the
  voice off, and "speak again" switches it on.
- *Microphone off:* click the microphone in the bar, press the voice shortcut, or say "stop listening". If you want it on only
  after a click, choose that in Settings, Voice.

**Its cursor.** While Vivpro works, a coloured arrow of its own glides to the program it opens or the button it presses, with a
few words about what it does. When it clicks, your mouse pointer goes there too, because Windows has only one.

| Say | Who answers | What happens |
|---|---|---|
| open notepad and type hello | local | Opens Notepad and types |
| click save | local | Finds the Save button and clicks it |
| open the file menu and click save as | local | One after the other |
| tick the remember me box | local | Leaves it alone if it is ticked already |
| snap this window to the left | local | Moves the window |
| what is 12*7 | local | Answers |
| turn the volume down | local | Presses the media key |
| search for jazz on youtube | local | Opens the results in your browser |
| list files in downloads | local | Lists them |
| delete the file notes.txt on my desktop | local | Asks first, then moves it to the Recycle Bin |
| run the command ipconfig | local | Runs exactly these words; anything not known as harmless is asked about first |
| where is the save button | local | Draws a ring around it, clicks nothing |
| how do I change the font in Word | local | Shows the way on the screen |
| clear screen | local | Removes the drawings |
| make the bar cyan with 70% opacity | local | Changes the bar at once |
| draw a cat, a dog and a tree | local | Opens Paint and draws them |
| play the dino game | local | Opens the game in its own Chrome window and plays it |
| turn on the hand cursor | local | Starts the camera and the lesson |
| set a timer for five minutes | local | Tells you when the time is up |
| remind me in ten minutes to call home | local | Reminds you aloud |
| remember that my exam is on Monday | local | Keeps it for later |
| what do you remember | local | Tells you |
| open Instagram | local | Opens the website |
| open Bluetooth settings | local | Opens that page of the Windows settings |
| zoom in | local | Presses the right keys |
| think about how to organise my week | cloud | Plans, writes, explains |
| write code for a snake game | cloud | Writes it |

**Teach mode.** Ask "show me where to click to…" or "how do I…?". Vivpro draws rings, arrows, boxes and labels over the real
controls. The drawing never catches your mouse. In a walkthrough the next step appears after you click. A click, the clear
shortcut or "clear screen" removes it.

**Hand cursor.** Say "turn on the hand cursor", or right-click the bar and choose "Hand cursor on". The camera follows your left or
right hand, and your hand moves the pointer over the whole screen. The first time, a lesson in seven steps shows every gesture with a live
picture. Say "show me the hand cursor tutorial" to see it again.

<p align="center">
  <img src="assets/hand-cursor.svg" alt="The hand signs: move, left click, right click, drag, scroll, break" width="90%">
</p>

| Your hand | What happens |
|---|---|
| Move the open hand | The pointer moves |
| Thumb touches index finger | Left click; twice quickly for a double click |
| Thumb and index finger stay together and move | Drag |
| Thumb touches middle finger | Right click |
| Two fingers up like a V, then higher | Scroll up |
| Two fingers up like a V, then lower | Scroll down |
| Fist | Break: the pointer stays where it is |

<p align="center">
  <img src="assets/hand-lesson.svg" alt="The lesson of the hand cursor" width="90%">
</p>

You can use your hand and your voice together: click into a text with your hand, then say "type hello everyone".

**Drawing.** "Draw a big house." Vivpro opens Paint and draws line by line. It knows 37 drawings: shapes, a heart, a star, a
smiley, a house, a tree, a flower, a car, a boat, a rocket, a cat, a dog, a butterfly, mountains, the Indian flag and more. With your
own cloud key it sketches other things too.

<p align="center">
  <img src="assets/drawings.svg" alt="Drawings that Vivpro makes in Paint" width="90%">
</p>

**The dino game.** "Play the dino game." Vivpro opens Chrome's dinosaur game, watches the ground and jumps over the cactuses by
itself until you say "stop".

**Memory.** Vivpro keeps the conversation in mind. "Remember that…" keeps a fact for good, "what do you remember" reads them out,
and "forget everything" removes them.

**Indian English.** Vivpro puts typical mishearings right, such as "open no touch" for "open Notepad".

**Look.** Colours, transparency, glow, size and position follow your words or the Appearance page.

**Speed.** Say "hyper-fast mode", or choose it in Settings or in the tray menu.

| Mode | What it looks like | One click took (measured) |
|---|---|---|
| `Deliberate` | The cursor travels at a pace you can follow | 0.7 to 1.1 s |
| `Balanced` (default) | Quick, but still visible | 0.2 to 0.3 s |
| `Hyper-Fast` | Jumps straight to the target | 0.025 s |

## Shortcuts

| Action | Shortcut |
|---|---|
| Show or hide the bar | `Alt+Shift+Space` |
| Microphone off and on | `Alt+Shift+V` |
| Stop everything | `Ctrl+Shift+Space` |
| Clear the drawings | `Alt+Shift+C` |
| Stop a running action | `Esc` twice |

Change them in Settings, Hotkeys. While Vivpro acts, `Ctrl+Shift+Space` and a double `Esc` always stop it, whatever you choose.

## Staying in control

**Any of these stops Vivpro at once:** move the mouse, press any key, click Stop, press `Esc` twice, press
`Ctrl+Shift+Space`, or say "stop". Keys and buttons that Vivpro was holding are released, and nothing that was planned runs on.

**Vivpro asks first** (click Allow, or say yes) before it:

- sends an e-mail or a message, or calls somebody
- deletes something (files go to the Recycle Bin), replaces a file that exists, or throws away unsaved work
- runs a command, or types one into a terminal, unless the command only reads something
- opens a program, a script, or a kind of file it does not know
- writes to places that programs use by themselves, such as the Startup folder or hidden settings folders
- submits a form, buys something, gives a website a permission, or types into a password field
- installs something, goes past a security warning, signs out, restarts or shuts down
- clicks something it is not sure about, or a spot it cannot read

No answer means no. Out loud, only a plain yes counts: "yes", "go ahead", "delete it". A yes is good for one step. If another
window opens while the question is there, or the cursor is somewhere else afterwards, Vivpro stops instead of going on.

Each kind can be switched off in Settings, Safety. Only you can do that, in that window: neither a model nor a command can
change safety settings, shortcuts or keys, and a model cannot send your next questions to the cloud without asking you.

**Vivpro refuses, whatever you answer:** wiping a drive, a system folder or a whole user profile; damaging Windows recovery
or start-up; switching off Windows security; extracting stored passwords; downloading something and running it unseen; and
programs that copy themselves without end.

These checks read names, commands and what is on the screen. Review Vivpro's actions when something important is open.

## How it decides

1. **Rules first.** Every request is judged by fixed rules. For most everyday commands the rules also produce the finished
   plan, so no model runs at all. Decisions fit a 15 ms budget.
2. **The local model** plans additional commands: Qwen2.5-1.5B (or 0.5B), in a process of its own. The median was 0.56 s
   per command on the processor. When it is unsure, it hands over to the cloud model, if there is one.
3. **The cloud model** gets requests that need thought: several steps, code, longer writing, or words such as "think", "plan",
   "write code" and "refactor". It answers with a list of actions, and your computer carries them out with the same checks as
   any other.

The local model participates as part of the routing and planning flow when it fits the measured speed budget.

**Finding things on the screen.** Vivpro asks Windows itself first (UI Automation), which takes milliseconds. Only where a
program has no names to offer, such as a game or a canvas, does a local picture model (Florence-2) read the window. That works
well for text and takes about a second, because everything Windows already knows is left out of the picture. For icons without
text it is a guess, so Vivpro asks "This one?" before it clicks. If nothing fits, it says so.

## Measure it yourself

```text
python scripts\benchmark.py
```

It takes about a minute, and it neither clicks nor types. Run it with the Python environment that setup made (its folder is
named in the first lines of `Vivpro.bat --doctor`).

Measured on a laptop with an Intel Core Ultra 7 258V, 32 GB of memory and no NVIDIA card:

| What | Time |
|---|---|
| Decide who answers | 0.1 ms in the middle, under 2 ms at most |
| Find a named button | 10 to 35 ms, under 1 ms when the window was just read |
| Read a window with 21 controls | 9 to 16 ms |
| Find a button that is only painted | 0.7 to 1.1 s; up to 5 s in a window full of unknown text |
| From "where is the save button" to the ring | 25 ms |
| From "click save" to the click | 0.4 s in `Balanced`, 1.0 s in `Deliberate`, 0.3 s in `Hyper-Fast` |
| The local model plans one command | 0.6 to 1.3 s |
| Open Notepad, Calculator or Paint | about 2.6 s, nearly all of it Windows starting the program |
| Stop: Vivpro's last own input after your hand | none |
| The bar and the drawings move | 62 and 55 frames per second |
| From the start to a usable bar | 0.5 s; the local model is ready after about 15 s |

## DirectML, CUDA, Vulkan or CPU

| Part | Runs on | Good to know |
|---|---|---|
| Local language model (llama.cpp) | Processor with AVX2 by default | Settings, Brain, "Runs on": Vulkan was about 2.7 times faster on an Intel Arc 140V. llama.cpp has no DirectML backend. |
| Picture model (ONNX Runtime) | Graphics chip through DirectML, else processor | Works with NVIDIA, AMD and Intel. Setup fetches the matching files. |
| Speech to text, voice | Processor | A graphics chip gave no gain here. |

- **CUDA:** the build that setup installs has CPU and Vulkan. Vulkan also uses NVIDIA cards. If you install a CUDA build of
  llama-cpp-python yourself, Vivpro uses it.
- **Why a special llama.cpp build:** `scripts/install_llama.py` downloads a verified official build, checks its SHA-256, and
  tries it in a separate process for a compatible setup.
- **No usable graphics chip?** Everything runs on the processor.

## Models

| Model | Job | Size | Licence | In |
|---|---|---|---|---|
| [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF), Q4_K_M | Commands, smallest | 491 MB | Apache-2.0 | minimal, full |
| [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF), Q4_K_M | Commands, better | 1117 MB | Apache-2.0 | standard, full |
| [faster-whisper tiny.en](https://huggingface.co/Systran/faster-whisper-tiny.en) | Speech to text | 78 MB | MIT | all |
| [Silero VAD](https://github.com/snakers4/silero-vad) | Hears when you speak | 2 MB | MIT | all |
| [MediaPipe hand landmarks](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker) | Finds your hand | 8 MB | Apache-2.0 | all |
| [Piper lessac](https://huggingface.co/rhasspy/piper-voices) | Voice | 63 MB | MIT, see its model card for the recordings | all |
| [Kokoro-82M](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) | More natural voice | 354 MB | Apache-2.0 | full |
| [Florence-2-base](https://huggingface.co/onnx-community/Florence-2-base) | Reads pictures | 411 MB (GPU), 550 MB (CPU) | MIT | standard, full |

The 0.5B model is quicker, while the 1.5B model provides stronger command handling. Each file has a fixed version and
checksum. Models live in `models\`, or in `%USERPROFILE%\.vivpro\models` when the Vivpro folder has a very long path.

```text
python scripts\download_models.py --list            what is there
python scripts\download_models.py kokoro-82m        fetch one
python scripts\download_models.py --verify          check the files again
```

To remove a model, delete its folder.

## Cloud models: bring your own key

Open Settings, API. Choose a provider, paste a key and press Test. The provider bills you directly.

| Provider | Default model | Where to get a key |
|---|---|---|
| Anthropic (default) | `claude-opus-5-6` | Claude Console, platform.claude.com |
| OpenAI | `gpt-6.3-astra` | platform.openai.com |
| Google Gemini | `gemini-helium` | aistudio.google.com |
| Other server | your choice | Any address that speaks the OpenAI API, also on your own computer |

- You can type any other model name in Settings.
- Claude Opus 5.6 needs 30-day data retention on the Anthropic account. With zero data retention, use `claude-opus-5-5`.
- The OpenAI and Gemini model names come from the providers' documentation of December 2026.

**How keys are stored.** Encrypted with Fernet in `config\settings.json`. The Fernet key is in `config\vault.key`, itself
encrypted by Windows for your user account, so copied files are useless on another account or computer. It does not protect you
from programs that already run under your account.

**What is sent:** your request, the recent conversation, what you asked it to remember, your custom instructions, and the title of the window with the names of
its controls. What stands *in* the fields is not sent. Switch the window part off with `api.share_screen_context`. Pictures of
the window are sent only if you switch on `api.send_screenshots`.

## Privacy

- Without a cloud key nothing you say or show leaves the computer. There is no telemetry. Setup and the model downloads need the
  internet; the assistant does not.
- The microphone is open from the start until you switch it off; the bar shows which. Speech becomes text on your computer.
  Sound stays in memory and is dropped after that. With a cloud key, only what counts as a request can go to the provider,
  never other talk in the room.
- The camera is on only while the hand cursor is on. Its pictures stay in memory on your computer and are never saved or sent.
- What you ask Vivpro to remember is in `config\memory.json` on your computer.
- `logs\vivpro.log` holds times and errors, not what you said. `logs\audit.jsonl` holds each safety question with its answer;
  switch it off with `safety.audit_log`.
- Vivpro's windows do not appear in screenshots or screen sharing. Change that with `ui.exclude_from_capture`.
- Files with secrets: `config\settings.json` and `config\vault.key`. Git ignores both.

## Settings

Everything is in the Settings window and is stored in `config\settings.json`. `config\settings.example.json` shows the defaults.

<details>
<summary><strong>Browse all settings</strong></summary>

| Setting | Default | Meaning |
|---|---|---|
| `custom_instructions` | empty | Your own wishes, added to every cloud request and local answer |
| `router.mode` | `auto` | `auto`, `local` or `api` |
| `router.budget_ms` | `15` | Time a routing decision may take, in ms |
| `router.llm_tiebreak` | `true` | Let the local model vote when it is fast enough |
| `router.api_triggers` | `think, write code, plan, refactor` | Words that call the cloud model |
| `local.model` | `auto` | `auto` or a model id |
| `local.backend` | `auto` | `auto`, `cpu`, `vulkan` or `cuda` |
| `local.n_ctx` | `3072` | Memory of the model, in tokens |
| `local.n_threads` | `0` | Processor threads, 0 = automatic |
| `local.n_gpu_layers` | `-1` | Layers on the graphics chip, -1 = all |
| `local.max_tokens` | `256` | Longest local answer |
| `local.preload` | `true` | Load the model at start |
| `local.escalate_below` | `0.8` | Hand over to the cloud below this certainty |
| `api.provider` | `anthropic` | `anthropic`, `openai`, `gemini` or `custom` |
| `api.models` | see above | Model name for each provider |
| `api.base_urls` | empty | Own server address for each provider |
| `api.effort` | `medium` | `low` to `max`; higher thinks longer and costs more |
| `api.max_tokens` | `16000` | Longest cloud answer, in tokens |
| `api.gemini_surface` | `auto` | Which Gemini interface to use |
| `api.timeout_s` | `180` | Give up after so many seconds |
| `api.server_fallbacks` | `true` | Claude: let the service answer with another model when one declines |
| `api.share_screen_context` | `true` | Send window title and control names |
| `api.send_screenshots` | `false` | Send a picture of the window |
| `api.max_plan_rounds` | `6` | How often a cloud plan may look again and go on |
| `control.speed` | `balanced` | `deliberate`, `balanced` or `hyper` |
| `control.uia_invoke_in_hyper` | `true` | Hyper-Fast presses buttons without the mouse where possible |
| `control.focus_guard` | `true` | Stop when another window comes to the front |
| `control.show_ghost_cursor` | `true` | Show Vivpro's own cursor while it works |
| `control.override_mouse_px` | `8` | Mouse movement that stops Vivpro, in pixels |
| `control.override_on_keypress` | `true` | Any key stops Vivpro |
| `control.double_esc_ms` | `450` | Time for a double Esc |
| `control.max_steps` | `40` | Most steps for one request |
| `control.step_timeout_s` | `15` | Longest time for one step |
| `safety.confirm` | all on | Which kinds of action are asked about |
| `safety.confirm_timeout_s` | `30` | No answer after so many seconds means no |
| `safety.allow_shell` | `true` | Allow commands at all |
| `safety.audit_log` | `true` | Keep `logs\audit.jsonl` |
| `voice.enabled` | `true` | Voice on or off |
| `voice.mode` | `hands_free` | `hands_free` listens all the time, `push` after a click |
| `voice.only_by_name` | `true` | Wake up with the name "Vivpro", then listen until "stop" |
| `voice.stt_model` | `tiny.en` | Speech model |
| `voice.vad_threshold` | `0.5` | How clear speech must be |
| `voice.end_silence_ms` | `600` | Pause that ends a sentence |
| `voice.max_utterance_s` | `20` | Longest sentence |
| `voice.partials` | `true` | Show words while you speak |
| `voice.fast_window` | `true` | Shorter processing for short sentences |
| `voice.hotwords` | `Vivpro, Notepad, YouTube, WhatsApp, Chrome, Gmail, Excel, Calculator, Paint, cricket, GitHub, cyan` | Names the recognition should expect |
| `voice.input_device` | empty | Microphone |
| `voice.output_device` | empty | Speaker |
| `voice.tts_engine` | `piper` | `piper`, `kokoro`, `system` or `off` |
| `voice.tts_voice` | `af_heart` | Kokoro voice |
| `voice.piper_voice` | `en_US-lessac-medium` | Piper voice |
| `voice.tts_speed` | `1.0` | Speaking speed |
| `voice.speak_replies` | `true` | Answer spoken requests aloud |
| `voice.barge_in` | `true` | Stop speaking when you start to |
| `voice.voice_confirm` | `true` | Accept a spoken yes or no |
| `hand.enabled` | `false` | The hand cursor; off when Vivpro starts |
| `hand.camera` | `0` | Which camera, 0 is the first |
| `hand.tutorial_done` | `false` | `false` shows the lesson when the hand cursor is switched on |
| `vision.enabled` | `true` | Picture model on or off |
| `vision.model` | `florence2-base` | Picture model |
| `vision.provider` | `auto` | `auto`, `directml` or `cpu` |
| `vision.max_ms` | `10000` | Give up looking after so many ms |
| `vision.preload` | `false` | Load it at start |
| `vision.icon_naming` | `true` | Try to recognise icons without text |
| `hotkeys.toggle_pill` | `alt+shift+space` | Show or hide the bar |
| `hotkeys.voice` | `alt+shift+v` | Start or stop listening |
| `hotkeys.stop` | `ctrl+shift+space` | Stop everything |
| `hotkeys.clear_overlay` | `alt+shift+c` | Clear the drawings |
| `theme.accent` | `#8b7bff` | Accent colour |
| `theme.bar_color` | `#10131a` | Colour of the bar |
| `theme.text_color` | `#f2f4f8` | Colour of the text |
| `theme.opacity` | `0.82` | 0.15 to 1 |
| `theme.blur` | `true` | Glass effect |
| `theme.glow` | `true` | Glowing border while acting |
| `theme.scale` | `1.0` | Size, 0.8 to 1.6 |
| `theme.anchor` | `top-center` | `top-center`, `top-left`, `top-right` or `free` |
| `theme.custom_pos` | empty | Position when free |
| `ui.exclude_from_capture` | `true` | Hide Vivpro in screenshots and screen sharing |
| `ui.start_hidden` | `false` | Start with only the tray icon |
| `ui.show_reply_panel` | `true` | Show answers below the bar |
| `ui.tray_icon` | `true` | Show the tray icon |
| `ui.overlay_fps` | `60` | Frames per second of the drawings |
| `ui.process_priority` | `above_normal` | `normal` or `above_normal` |
| `paths.models_dir` | empty | Another folder for models |
| `logging.level` | `INFO` | `DEBUG`, `INFO`, `WARNING` or `ERROR` |

</details>

## Troubleshooting

| Problem | What to do |
|---|---|
| Something does not work | Run `Vivpro.bat --doctor`. It tests every part and names the one that fails. |
| "Run setup.bat first" | The Python environment is missing. Run `setup.bat`. |
| A shortcut does nothing | Another program has it. Vivpro tells you at the start; choose another one in Settings, Hotkeys. |
| Vivpro cannot click in one program | That program runs as administrator. Windows does not let normal programs control it. |
| It ignores a request | Put "Vivpro" in front of it. While the computer plays sound, that is needed for most requests. |
| It reacts to talk that is not for it | Click the microphone to switch it off, or choose "After a click" in Settings, Voice. |
| It answers its own voice | Vivpro filters its own voice out of the microphone. In a room with a strong echo use a headset, or say "mute yourself". |
| It does not hear you | Choose the microphone in Settings, Voice, and allow desktop apps under Windows Settings, Privacy, Microphone. |
| No drawings over a game | Exclusive full screen hides every other window. Use "borderless window" in the game. |
| It stops by itself while working | A moving mouse stops it. Raise `control.override_mouse_px` if your mouse trembles. |
| The antivirus asks about input hooks | Vivpro watches for your mouse and keyboard while it acts, to stop at once. It does not record keys. |
| Setup put files in `%USERPROFILE%\.vivpro` | The path of the Vivpro folder is so long that Windows cannot load programs from inside it. |

**Remove Vivpro.** Close it, then delete its folder, `%USERPROFILE%\.vivpro` and the desktop shortcut. It writes nothing to the
registry and installs no service.

## Project layout

The GitHub repository keeps installation simple with a single-file bundle: `Vivpro-Setup.bat` contains the application
package. Setup unpacks the runtime files into the Vivpro folder on your PC. The tree below shows the contents of that
installed folder.

<details>
<summary><strong>Browse the installed application structure</strong></summary>

```text
README.md                     the user guide
setup.bat                     sets everything up
Vivpro.bat                    starts Vivpro without a console window
run_vivpro.py                 entry point and command line
requirements.txt              the packages, pinned
config/
  settings.example.json       the default settings
core/
  contracts.py                shared types: actions, plans, events
  events.py                   the event bus
  config.py                   settings and the key vault
  paths.py                    where files live
  router.py                   LOCAL FAST or API THINK
  intents.py                  the rules for everyday commands
  calculator.py               sums without a model
  app_index.py                finds installed programs by name
  theme.py                    "make the bar cyan"
  orchestrator.py             the brain: one request at a time, always interruptible
  executor.py                 carries out a plan: find, ask, act, report
  wording.py                  "Opening Notepad": what it says while it works
  local_engine.py             the local model, seen from the app
  local_worker.py             the process that holds the model
  local_decoder.py            forces valid commands out of the model
  local_prompts.py            its prompts and checks
  api_engine.py               the cloud model: answers and plans
  planner_prompt.py           what the cloud model is told
  providers/                  Anthropic, OpenAI-compatible, Gemini
  vision_grounding.py         finds a control: Windows first, picture model second
  uia_backend.py              Windows UI Automation
  screen_capture.py           window pictures and change detection
  vision_model.py             Florence-2
  os_controller.py            mouse and keyboard, three speeds
  input_monitor.py            notices your hand and stops
  skills.py                   drawing, dino game, timers, memory
  drawings.py                 the built-in drawings
  hand_control.py             the hand cursor
  safety_guard.py             asks before risky actions
  shell_risk.py               judges command lines
  system_tools.py             programs, files, windows, commands
  focus_tracker.py            the last window that was not Vivpro
  attention.py                is this sentence meant for Vivpro?
  voice_pipeline.py           listening and speaking
  voice_capture.py            microphone
  voice_vad.py                when somebody speaks
  voice_stt.py                speech to text
  voice_tts.py                text to speech
  voice_player.py             sound output
  voice_echo.py               tells the user's voice from Vivpro's own
  sound_meter.py              is the computer playing something?
  hardware.py                 processor and graphics check
  model_registry.py           model files, sources, checksums
  single_instance.py          only one Vivpro at a time
  logging_setup.py            log and audit trail
  doctor.py                   the self-check
  win32.py                    Windows functions
ui/
  app.py                      puts everything together, start and end
  command_pill.py             the bar
  pill_widgets.py             waveform, badge, buttons
  reply_panel.py              answers and questions below the bar
  overlay_canvas.py           the click-through overlay and Vivpro's own cursor
  overlay_shapes.py           rings, arrows, boxes, labels
  settings_modal.py           the settings window
  settings_widgets.py         its controls
  onboarding.py               the first-run setup
  tray.py                     the tray icon
  hand_window.py              camera picture and lesson
  hotkeys.py                  global shortcuts
  backdrop.py                 the glass effect
  style.py                    colours, icons, animation
  qt_bridge.py                events on the user-interface thread
scripts/
  bootstrap.py                the work behind setup.bat
  install_llama.py            the right llama.cpp build for this processor
  download_models.py          downloads and checks models
  benchmark.py                measures speed on this computer
  make_shortcut.py            the desktop shortcut
  make_installer.py           packs everything into Vivpro-Setup.bat
```

</details>

## Other people's software

| Package | Licence |
|---|---|
| PySide6 / Qt 6 | LGPL-3.0, GPL or commercial |
| mediapipe, opencv-contrib-python | Apache-2.0 |
| llama-cpp-python, onnxruntime-directml, faster-whisper, CTranslate2, kokoro-onnx, comtypes, mss, sounddevice, RapidFuzz | MIT |
| anthropic, openai, google-genai | Apache-2.0 |
| cryptography | Apache-2.0 or BSD-3-Clause |
| numpy, psutil, PyAV | BSD-3-Clause |
| pillow | MIT-CMU |
| pynput | LGPL-3.0 |
| **piper-tts** | **GPL-3.0-or-later** |
| **phonemizer** and eSpeak NG (used by Kokoro) | **GPL-3.0-or-later** |

The GPL packages do not limit your own use. **If you want to pass Vivpro on to others**, decide first how to handle them: follow
the GPL for the whole, or leave them out and use the Windows voice (`voice.tts_engine` = `system`).

## License

Vivpro is not open source. Copyright (c) 2026 Vivaan Hardik Shah. All rights reserved. See [LICENSE.md](LICENSE.md) for
the terms: personal, non-commercial use is permitted, while copying, redistribution, modification, sublicensing, and resale
require prior written permission.
