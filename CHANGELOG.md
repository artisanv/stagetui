# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [1.0.1] — 2026-11-28

stagetui 1.0.1 and stagetui-web 1.0.2: fixes found by going through every example.
`pip install -U "stagetui[web]"` gets both; stagetui-3d and stagetui-video stay at 1.0.0.

### Fixed
- **Tab reaches every widget**, also those scrolled out of view: it scrolls them into
  view (before, Tab went round only what was visible).
- **Ctrl+PgDn / Ctrl+PgUp switch tabs from anywhere**: a focused table, tree, log or
  code view took them for a plain PgDn / PgUp.
- **Removing an open dialog from code gives the focus back** to where it was (as
  hiding it does). Before, nothing had the focus, so typing a "q" next quit the app —
  after answering `ask_permission()`, for one.
- **The last pane fills the screen again**: closing panes until one is left kept it
  in its split, instead of shrinking it into a small card (and the split keeps its id).
- `app.query("#id")` answers with what is on screen: a pane closed with its × raises
  a clear error instead of giving an object whose content is gone, and a new pane can
  take the id. Writing to a chat message after its chat was closed does nothing.
- **Toasts grow to fit their message** (up to 4 lines) instead of cutting it off.
- An add-on pane's status line (a file name, a page title) shows **Arabic joined and
  in reading order**.
- **Markdown**: a document given at the start opens at its top (it opened scrolled to
  the end); text streamed in still keeps the end in view. A link keeps the
  punctuation stuck to it on its line — no line starts with "),".
- In pictures of text (Kitty, Ghostty, WezTerm, PNGs), "…", "—", « » and ✓ next to
  Arabic are drawn where they belong ("اكتب هنا…" drew the "…" between the words).
- In a tree, → on an open folder goes to its first item; on a file (and ← at the top)
  the arrow stays in the tree instead of jumping to another widget.
- Web add-on 1.0.2: an address that can't be opened isn't reported as a page titled
  with its host's name (Chrome's error page); the status line says why it failed.

### Examples
- New: `examples/14_helmet.py`, the *Damaged Helmet*, a real glTF model with pictures
  on its surface. It downloads the free Khronos sample once (it is not part of
  stagetui), or takes a path to it.
- 07 (harness): after answering a permission question, typing goes back to the prompt;
  closing the Chat, Changes or Terminal pane no longer crashes `/run`, `/diff` or a
  question — the agent opens the pane again.
- 08 (workspaces): a saved layout comes back for every tab, not only the first.
- 09 (detach): closing the Log pane no longer crashes it; the Ctrl+Shift+D shortcut is
  gone (the shell has the focus and took it as Ctrl+D, ending the shell).
- 05, 11, 13, 14: key names are lowercase (a capital means Shift); every theme keeps
  its own, readable accent; a clear message when the video example can't make its clip.
- 10: the pulse add-on runs on Windows too (`stagetui-plugin-pulse.cmd`).

## stagetui-web [1.0.1] — 2026-11-28

Only the web add-on changes (`pip install -U stagetui-web`); the others stay at 1.0.0.

### Fixed
- Web add-on: a page that is slow to finish loading (a picture or frame still coming)
  no longer holds up the pane. Pictures, keys and clicks keep working, a new address
  goes at once, and a page whose load signal was missed no longer stays blank for
  30 seconds before showing a wrong "couldn't open" message.

## [1.0.0] — 2026-11-28

stagetui 1.0: the first stable release. Everything in the docs works today on
Linux, macOS and Windows, and code written for 1.0 keeps working in every 1.x
version. New in this release: keys you can rename or turn off, and the 3D add-on
(`pip install stagetui-3d`, or `pip install "stagetui[3d]"`).

### Added — keys you can rename
- **Customizable keys.** Every key stagetui itself answers to has a name (`quit`,
  `prefix`, `close_pane`, `split_right`…). An app renames them or turns them off with
  `KEYS = {"quit": "ctrl+q", "close_pane": "w", "pane_menu": None}`. It stays safe:
  there is always a quit key, the prefix key can't be turned off, and one key never
  does two jobs — a mistake is explained (what, why, how to fix it) when the app
  starts. Your `BINDINGS` still come first: `("q", "save")` makes q save.
- `CONFIRM_QUIT = True` asks "Quit this app?" before a quit key (or × on the last
  pane) quits.
- **Your own keys for every app**, in `keys.json` in the stagetui settings folder
  (`~/.config/stagetui/`, or `%APPDATA%\stagetui\` on Windows) or wherever
  `STAGETUI_KEYS` points. A mistake there never stops an app: that entry is skipped
  and one message says so. Tests and agents (headless) read only `STAGETUI_KEYS`.
- See every key: `stagetui keys [app.py] [--json]`, `ts.keys()`, `app.keys()` /
  `Driver.keys()`, and the `keys` tool in `stagetui mcp` (and `drive`).
- **Add-on pane keys**: every add-on's keys can be renamed or turned off, per pane —
  `StagePane("video", keys={"play_pause": "k", "mute": None})`. The line at the
  bottom of the pane shows the keys in effect.
- Docs: [Keys](docs/keys.md).

### Added — Milestone 6d: 3D
- **`stagetui-3d`**, the 3D add-on (its own package): `StagePane("3d", path="model.glb")`
  shows glTF (`.glb`, `.gltf`), OBJ (with `.mtl` colors and pictures) and STL models.
  Drag to turn, right-drag to move, the wheel zooms; Space spins, W shows the wires,
  G the floor grid, R starts over. From code: `load`, `view`, `spin`, `wireframe`,
  `grid`, `reset`, `save` (a PNG of the view) and `state`; the `loaded` event.
  It draws on the computer's processor (every core) — no graphics card or driver —
  with smooth edges once the model holds still. No new libraries.
- `examples/13_3d.py`: a model viewer; with no file it makes a colorful knot.
- **Drag** for tests and agents: `d.drag("#id" or (x, y), (x, y))`, the step
  `{"drag": {"from": …, "to": …}}`, and the `drag` tool in `stagetui mcp` / `drive`.

### Changed
- **The 3D add-on is on PyPI**: `pip install stagetui-3d` or `pip install "stagetui[3d]"`.
  Picking *3D* in a pane's menu now offers to install it (it no longer says "coming
  soon"), and so does `stagetui plugins install 3d`. The `video`, `web` and `3d`
  extras ask for version 1.0.0 of those add-ons, and each add-on asks for stagetui
  1.0.0 or newer.
- **Clicking × on the last pane closes the app.** In a window attached to a running
  session it asks *Detach* or *Quit* first; in a pane's own pop-out window it puts the
  pane back where it came from. **Ctrl+Space** then **x** on the last pane does the same.
  (Before, the last pane stayed and a message said "This is the last pane".)
- **Hidden panes pause.** When an add-on's pane is switched to another type, or sits in
  a tab you aren't looking at, the add-on is told with a new `shown` message: video
  pauses its sound and picture (and plays on when you come back, if it was playing),
  a hidden web page is frozen, so it makes no sound at all and sends no pictures,
  and 3D stops drawing. Older add-ons simply ignore the message and keep going as before.
- Add-on API (`stagetui-plugin-api`): `PaneSource::shown(bool)` and the
  `{"t": "shown", "shown": true | false}` message; `serve()` asks for no frames while
  the pane is hidden. Python add-ons get `Plugin.shown(shown)` the same way.

### Fixed
- Closing a pane stops what runs in it right away — an add-on (video, web, 3D) or a
  shell — instead of when the app quits. The screen doesn't wait for it, and no
  finished process is left behind.
- An add-on that isn't published yet can never be installed by name, from any path.

## [0.1.0a6] — 2026-11-27

(0.1.0a5 was released for the web add-on only.)

### Added
- A picture gallery in the README: every example, drawn by stagetui itself.
  `python scripts/screenshots.py` makes the pictures again from the real examples.

### Fixed
- Arabic (and other right-to-left or complex text) typed after English in a text
  box — "Sara · سارة" — now has joined letters in the right order.
- The web add-on could keep saying "loading" after a page had loaded.
- The web add-on no longer waits for a page to finish loading before it shows
  pictures and handles input. A slow first page could freeze the pane.
- `examples/10_plugins.py` plays a sample clip when the Video add-on is installed,
  instead of saying "no video given".

## [0.1.0a4] — 2026-11-27

### Added — Milestone 6c: web
- **`stagetui-web`**, the web add-on (its own package): `StagePane("web", url=… or path=…)`
  shows a real page from the Chrome, Chromium, Edge or Brave already installed (headless;
  nothing is downloaded). Chrome's screencast sends a picture when the page changes; clicks,
  the wheel and typing (any language) go to the page. Ctrl+L types an address, Alt+← / Alt+→
  back and forward, F5 reload. Option `zoom`; calls `navigate`, `back`, `forward`, `reload`,
  `evaluate` (JavaScript), `state`; events `navigated`, `title`, `loaded`.
- CI job for the web add-on on all three systems (with the runner's Chrome), release workflow
  `release-web.yml` (tags `web-v*`), example `12_web.py`, docs: Add-ons → Web.
- The web add-on is offered for install in apps.

## [0.1.0a3] — 2026-11-27

### Changed
- README and PyPI page: a calm "Alpha" note instead of the red work-in-progress warning.

## [0.1.0a2] — 2026-11-27

Milestones 5 and 6a–6b: sessions, workspaces, panes in their own windows, add-ons, video.
The video add-on is its own package: `pip install stagetui-video`.

### Added — Milestone 6b: video
- **`stagetui-video`**, the video add-on (its own package): `StagePane("video", path=… or
  url=…)` plays files and links with sound. Space pause, ← → seek (Shift: 30 s), ↑ ↓ volume,
  M mute, Home start over; click pauses, wheel changes the volume; a status line
  (`▶ 01:23 / 04:56 · volume 80%`). Options `autoplay`, `loop`, `volume`, `muted`, `start`;
  calls `play`, `pause`, `toggle`, `seek`, `volume`, `mute`, `state`; events `ended`, `state`.
- ffmpeg comes from `imageio-ffmpeg` (a dependency of the add-on); sound plays through `cpal`
  (ALSA on Linux — the system's own library, so PipeWire/PulseAudio work — CoreAudio, WASAPI).
  The sound is the clock; pictures follow it, decoded at the pane's size (up to 1280×720).
- Release workflow `release-video.yml` (tags `video-v*`), CI job for the add-on on all three
  systems, example `11_video.py`, docs: Add-ons → Video.
- Fixed: a pane that only said "not installed" was moved to a picture terminal.

### Added — Milestone 6a: add-ons
- **Add-ons (plugins)**: pane types served by their own program, `stagetui-plugin-<name>`,
  found next to the app's Python, in `STAGETUI_PLUGIN_PATH` or on the `PATH`. They show
  frames (pictures) with each terminal's best graphics, get keys/mouse/paste, send events
  (`on_<name>`), answer calls (`pane.content.call(...)`), and crash on their own: the pane
  says so and Enter restarts. Processes are tracked by the reaper.
- New crate `stagetui-plugin-api` (protocol + `PaneSource` trait + `serve()`), and
  `stagetui.plugin` to write add-ons in Python; `Canvas.rgba()`; `StagePlugin`;
  `ts.plugins()`; `stagetui plugins [install <name>]`.
- **Install on first use**: picking an add-on that isn't installed asks "Install …?" and
  installs it into the app's Python (pip, or uv) inside the pane. Official add-ons (video,
  web, 3D) show "coming soon" until we publish them (never installed by name before then).
- **Real pictures**: in a terminal that draws pictures with blocks, a picture add-on opens
  by itself in Ghostty, Kitty, WezTerm or foot if one is installed — or stagetui offers to
  install one (pacman / apt / dnf / zypper, Homebrew, winget), running in the pane.
- The "Leave?" prompt became a general dialog; `Key::name()`; example `10_plugins.py` with
  a sample add-on in `examples/plugins/`; docs: Add-ons.

### Added — Milestone 5b
- **"Leave?" prompt**: q, Ctrl+C or Esc in an attached window asks *Detach* (default),
  *Quit app* or *Cancel*, so a background app is never stopped by accident. Apps run with
  `python app.py` still quit with q.
- **Panes pop out into their own terminal window**: the ↗ header button, the pane menu,
  Ctrl+Space then o, the `pop_out` action, or `widget.detach()` / `attach()`. The window
  runs `stagetui attach <app>:<pane>`; closing it snaps the pane back, with everything
  still running. Its spot in the app shows "↙ Bring it back".
- Terminal launcher: Kitty, Ghostty, WezTerm, foot, Alacritty, Konsole, GNOME Terminal,
  xterm, mintty, Windows Terminal, Terminal.app / iTerm2 (AppleScript), tmux; over SSH it
  shows the command instead. `LAUNCHER = "..."` on the app or `STAGETUI_LAUNCHER` override it.
- `stagetui attach app:pane` shows one pane in any terminal; session protocol 2.
- `09_detach.py` has panes to pop out.

### Added — Milestone 5a: sessions and workspaces
- **Sessions**: every interactive app is a session other terminals can attach to, over a private
  local socket (user-only folder, `0600`; named pipes on Windows) with a per-session secret token.
- `stagetui start app.py [--name] [--detached] [-- args]` runs an app in the background (output to a
  private log; a crash shows its last lines), `stagetui attach [name]`, `stagetui sessions [--json]`,
  `stagetui stop [name]`. **Ctrl+Space then d** detaches; the app keeps running.
- Several windows can show one app at the same time, each drawn with its own terminal's graphics
  (Kitty pictures in one, half blocks in another); the app takes the size of the window used last.
- `ts.sessions()`, `app.session`, and `app.background(coro)` for long-running async work.
- **Workspaces**: `StageWorkspaces` (Blender-style tabs; Ctrl+Space then 1–9),
  `app.workspace()`, `app.save_workspace()`, `app.load_workspace()`, `app.workspaces()`.
  Layouts are plain JSON; loading re-uses panes by id, so shells and chats keep running.
  Panes remember their options so saved layouts can rebuild them.
- Agent tools (MCP and `drive`): `workspace`, `load_workspace`, `save_workspace`.
- Example `09_detach.py` (a pretend agent that keeps working), workspace tabs and saved layouts in
  `08_workspace.py`; docs: Sessions, Panes → Workspaces.
- New dependency: `interprocess` (local sockets / named pipes).

### Fixed
- `pane.content` found nothing in an app that had not been drawn yet (background sessions).

## [0.1.0a1] — first alpha

### Changed
- **Renamed to `stagetui`** (the name `termstage` was already taken on PyPI and crates.io):
  `pip install stagetui`, `import stagetui`, the `stagetui` command, crates `stagetui-core` /
  `stagetui-cli`, environment variables `STAGETUI_*`, and the error class `StageError`.

### Added — Milestone 4b: agent interface
- `stagetui drive app.py` (JSON-RPC 2.0 over stdio) and `stagetui mcp app.py` (MCP tools: snapshot with optional PNG, press, type, click, scroll, resize, wait, query, list_panes, set_pane_type); app output is kept off the protocol channel.
- `StageApp.drive()` → `Driver` for step-by-step headless control; `run_headless` is built on it.
- `capture_text()`, `capture_tree()`, `capture_png()` on running apps.
- pytest plugin (`stage_snapshot` fixture, `--stage-update`), golden text and PNG comparison with a tolerance (`_core.png_diff`).
- Docs: Let AI agents see and use your app.

### Added — Milestone 4a: harness kit and Blender-style panes
- `StageChat` (user / assistant / system / tool messages, streaming via `msg.append`, follow mode, select + copy with OSC 52), `StageMarkdown` (streaming Markdown with a cache of finished blocks; headings, emphasis, lists, task lists, quotes, tables, syntax-highlighted code blocks; RTL paragraphs), `StagePrompt` (multi-line, history, `/` commands and `@` file completion, paste).
- `StageCode` (syntect, 150+ languages, line numbers), `StageDiff` (similar; hunks with accept/reject, `result`), `StageToolCall` (collapsible, spinner/✓/✗), `StagePermission` and `await app.ask_permission(...)`, `StageLog` (ring buffer, level colors, filter).
- `StageTerminal`: a real program in a pseudo-terminal (portable-pty, ConPTY on Windows) rendered with vt100; keys, paste, mouse and scrollback; tracked by the reaper.
- Blender-style panes: `StagePane(type, **options)`, header with type menu and split/close buttons, stash-and-restore when switching, `@ts.pane_type`, `app.panes()`, prefix key (`Ctrl+Space`) for pane commands from anywhere.
- Widget methods over one channel (`call`), outside wake-ups for shell output, clipboard (OSC 52).
- Examples `07_harness.py` (pretend agent) and `08_workspace.py`; docs: Build an AI agent harness, Panes.
- New dependencies: pulldown-cmark, syntect (pure-Rust regex), similar, portable-pty, vt100.

### Added — Milestone 3: layout, widgets, interaction, motion
- `taffy` flex/grid layout: `Stage` (vertical, horizontal, grid), `width`/`height` in cells or `%`, `grow`; content centers when it fits and **scrolls** when it doesn't (scrollbars, wheel, PageUp/PageDown).
- `StageSplit` with ratios and mouse-draggable dividers; `widget.split()` / `widget.remove()` at runtime (nested splits collapse back).
- `StageTabs`, `StageModal` (dimmed backdrop, focus trap, Esc/click-outside, pictures underneath occluded), `StageBar` (status + shortcut hints), toasts via `app.notify()`.
- Controls: `StageButton` (3 variants), `StageInput` (RTL-aware editing, paste, password), `StageCheckbox`, `StageSelect` (dropdown), `StageProgress` (smooth eighth blocks, indeterminate), `StageSpinner`, `StageTable`, `StageTree`.
- Focus and input: Tab order, hover highlights, click-to-focus, mouse wheel, Kitty keyboard + legacy key normalization, `BINDINGS` with built-in actions, live theme switching.
- Motion: `fade`, `slide-up`, `slide-left`, `pop`, `pulse` — deterministic under a virtual clock; `reduce_motion` / `STAGETUI_REDUCE_MOTION=1`.
- Live `StageCanvas(on_frame=..., fps=...)` with back-pressure.
- Threaded runtime (input + dirty-driven render threads, GIL released); Python handlers may be `async`; `await app.run_async()`.
- Headless `run_headless(steps=[...])`: press, type, click, scroll, wait, resize; `settle=`.
- Lifecycle verbs on every widget: `update`, `load`, `show`, `hide`, `focus`, `split`, `remove`, `value`.
- `@ts.component` accepts functions returning a widget or a list; `Style` gains `shadow`, `width`, `height`, `grow`.
- Sixel/iTerm2/Kitty-direct views re-send only pictures that changed (live canvases stay cheap).
- Examples `05_ui_gallery.py`, `06_splits.py`; docs: Layouts, Making apps interactive, Motion.

### Changed
- Overflowing content now scrolls instead of being hidden behind a "more below" hint.
- `_core.run_app` / `run_headless` / `render_png` replaced by the `_core.App` class.

### Added — Milestone 2: text, Arabic/RTL, fonts, pictures
- Arabic/Persian/Urdu contextual shaping into presentation forms (tables generated from Unicode data), lam-alef ligatures, harakat kept on their letters.
- UAX #9 BiDi reordering per line, by grapheme cluster, with bracket mirroring; layout measured on shaped widths.
- BiDi-aware terminals (VTE) are switched to explicit mode (`CSI 8 l`) so text is never reversed twice.
- Bundled fonts: Noto Sans, Noto Sans Arabic, Noto Sans Devanagari, DejaVu Sans Mono; system fonts as fallback; `ts.fonts()` coverage report.
- Pixel text via cosmic-text: complex-script runs drawn as images on Kitty/Ghostty (`STAGETUI_TEXT_MODE`).
- Images: PNG, JPEG, GIF, WebP, BMP, SVG (crisp at any size). Encoders: Kitty (Unicode placeholders + direct), Sixel (exact palette or NeuQuant), iTerm2, half-blocks.
- `Canvas`: rectangles, rounded rectangles, circles, lines, polylines, linear/radial gradients, shaped text, images, PNG export.
- Widgets `StageImage` and `StageCanvas`; frames now carry reading-order text runs and image placements.
- Headless PNG rasterizer with geometric box drawing; `Snapshot.png`, `Snapshot.save()`; snapshot text in reading order.
- Verbs `ts.show`, `ts.draw`; CLI `stagetui show`, `stagetui render` (text, images, `.py` apps).
- Beginner-friendly documentation in `docs/`, with every example executed by the test suite.

### Added — Milestone 1: terminal core
- Cargo workspace: `stagetui-core` (engine), `stagetui-cli` (CLI), `stagetui-py` (PyO3 bindings); maturin `abi3-py311` packaging with zero Python runtime dependencies.
- Capability probing by querying the terminal (XTVERSION, Kitty graphics, Kitty keyboard, DECRQM 2026, cell/window pixel size, DA1 end marker), with tmux passthrough, Windows console support, and a pure, unit-tested resolver.
- Graphics protocol choice: Kitty (+ Unicode placeholders) → iTerm2 (WezTerm/iTerm2) → Sixel (Windows Terminal, foot, xterm) → half-blocks.
- RAII terminal guard with panic hook and SIGTERM/SIGHUP restore; Windows VT output + UTF-8 code pages.
- Session/View split; cell diff renderer with synchronized output and truecolor/256-color modes.
- Headless view: screen as plain text + JSON widget tree with stable ids; golden snapshot test.
- Zero-zombie reaper: process groups, Linux `PDEATHSIG`, Windows kill-on-close Job Object, and a detached sidecar that kills tracked processes and unlinks shared memory even after `kill -9`.
- `StageApp`, `StageCard`, `StageText`, `Style`, `@component`; 5 themes, friendly accents, 22 built-in icons; three-part `StageError` (`what` / `why` / `fix`).
- CLI: `stagetui inspect`, `stagetui doctor`.
- CI (Linux/macOS/Windows × Python 3.11/3.13/3.15/3.15t), release workflow with PyPI trusted publishing, `cargo deny`.
