# Build Queue

A pure Blueprint mod for [Whiskerwood](https://store.steampowered.com/app/2489330/Whiskerwood/) that builds your construction sites in the order you place them. The oldest sites that have their materials get High Priority; an optional Strict mode also pauses everything behind them.

- **Steam Workshop:** _link coming soon_
- No UE4SS or other loader. Works on existing saves.

## Install

Subscribe on the Steam Workshop, **or** download `BuildQueue.zip` from [Releases](../../releases) and unzip it into
`%LOCALAPPDATA%\Whiskerwood\Saved\mods\BuildQueue\`. Don't use both at once.

## Options (Settings > Mods)

| Option | Values | Default |
|---|---|---|
| Build Queue | On / Off | On |
| Build Queue: Mode | Priority / Strict | Priority |
| Build Queue: Sites at a time | 1, 2, 3, 5 | 1 |

- **Priority** never pauses anything: the head of the queue gets High Priority, everything else stays Normal. Sites you pause yourself are left alone.
- **Strict** also pauses every site after the head. Switching back to Priority, or Off, resumes everything the mod paused.
- Repairs/rebuilds and anything that builds in under 30 seconds (graves, raft docks, plank paths) are skipped.
- A site the game flags as short on resources doesn't block the queue; the next one gets priority.
- When a save loads, the queue starts in the game's load order; new sites go to the end.

## Logs and bug reports

Activity is written to `%LOCALAPPDATA%\Whiskerwood\Saved\Logs\modlog.txt`, tagged `[BuildQueue]`.
Please include those lines, plus what you expected, in bug reports.

## How it works

Blueprints can't call the game's pause/priority functions directly. The mod keeps a hidden copy of the game's
construction panel (`Details_Construction`), points it at each site, and sends the same `pauseConstruction` /
`setPriority` actions the panel's own buttons send. It changes at most 4 sites every 2 seconds of unpaused time.

## Building from source

1. Set up the Whiskerwood modkit: https://github.com/Whiskerwood-Modding/Whiskerwood-Project (custom UE 5.8).
   Run its `Automation\update.bat` after every game patch.
2. In the modkit, use Mod Tools > New mod... > `BuildQueue` (creates the folder and its PAL), and add an Actor Blueprint `BP_MapLoad`.
3. Run `tools/add_buildqueue_vars.py` in the editor (Tools > Execute Python Script) to add BP_MapLoad's 7 variables.
4. Open BP_MapLoad's Event Graph, select all, delete, and paste `blueprints/BP_MapLoad.txt`.
5. Compile, Save All, then Mod Tools > Cook & Install. Use `BuildQueue.uplugin` from this repo.
6. Load a save: the log should show `[BuildQueue] v1.0 ready`.

`workshop/` holds the Workshop description, preview and `workshop_upload.py` (Steamworks UGC through your logged-in Steam client).

## License

MIT, see [LICENSE](LICENSE). Created using the Whiskerwood modkit https://github.com/Whiskerwood-Modding/Whiskerwood-Project.
Whiskerwood is a trademark of its respective owners; this project is not affiliated with them.
