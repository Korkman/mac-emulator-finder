# Mac emulator finder

**[Open the finder](https://korkman.github.io/mac-emulator-finder/)**

It compares emulators of classic Macs, both 68k and PowerPC, for Windows, macOS, Linux, Haiku, iPhone and iPad, web browsers and computers without a system. Choose your computer and the features you need, and it shows the emulators which have them, side by side.

## Corrections
Something is wrong, outdated or missing? Please open an [issue](https://github.com/Korkman/mac-emulator-finder/issues) or a pull request which changes `emulators.csv`. A link to where it is documented helps a lot.

The values come from the documentation and partly from the source code of the emulators.

## How it works
`index.html` is the whole page. It reads the emulators from `emulators.csv` and the list behind the button "Updates" from `changelog.md` when it is opened, so there is nothing to build. GitHub Pages publishes all of them from the branch `main`.

To try it locally, run `python3 -m http.server` in this directory and open <http://localhost:8000/>. Opening the file directly does not work, because browsers do not let it load the CSV file then.

## emulators.csv
[SOURCES.md](SOURCES.md) lists where to find information about each emulator and which version was checked last.

One line per emulator. Their order does not matter, the page sorts them. An emulator has to be able to run programs of the user's choice, not only a fixed selection.

- `name`: forks of BasiliskII and SheepShaver without a name of their own are called `BII-` or `SS-` plus their author or project, with an entry for each of the two. The `note` spells it out.
- `links`: the destinations in the popup at the name, each with a label: `Homepage https://...; Downloads https://...`.
- `mac`: `68k`, `ppc` or both, separated by a space.
- `kind`: `hardware` (recreates real models), `os` (replaces parts of the Mac with its own code, like BasiliskII and SheepShaver) or `app` (starts single programs without Mac OS, like Executor). Those of the kind `app` never match the filter "Mac OS to run".
- `ease_of_use`: `GUI` if disks and settings can be chosen in a window, menu or web page, `Configfile` if you have to write a text file (even if a command line works too), `CLI only` if you have to write a command line. Building from source does not count, it is marked at the processor.
- `maturity`: `Experimental` if the author calls it a test version (alpha, beta, release candidate, work in progress), or if it is still at a low version number or without a regular release. `Young` if it has regular releases, but the first one is less than a year old. `Mature` if it has been around for longer and is past the test versions. For a fork with new features of its own, its own age counts. This column has to be updated by hand.
- `active_since`: the date of the first release or of the first change to the source code, whichever is older, or only the year (`2003`). For a fork, the date when the fork was started counts. This column does not change.
- `last_activity`: the date (`2026-12-27`) of the last change to the source code or of the last release, whichever is newer. Changes to nothing but the README do not count, nor do those to the AppImage builders. The page measures the age from the newest date in this column. A workflow runs `update-activity.py` once a month, which updates all emulators with a link to GitHub. The others, such as PCE, have to be updated by hand.
- `stars`: the stars of the project on GitHub. If there are several projects in `links`, the first one counts, but never an AppImage builder. The same workflow updates them. Empty if the emulator is not on GitHub.
- `windows`, `macos`, `linux`, `haiku`, `ios`, `android`, `web`, `bare`: the processors it is available for on this system: `x86_64`, `i386`, `aarch64`, `arm32`, for `android` and `web` always `any`. `bare` ("Baremetal") means that it starts without a host system. Those for `x86_64` are offered for all computers with such a processor, those for `aarch64` are for the Raspberry Pi and only offered for Linux, or if "Baremetal" is chosen as the host OS. `web` and `bare` also fill the features "Browser-based" and "Baremetal". Add `(source)` if it has to be built from source. Leave the field empty if it is not available.
- Features: `yes`, `no`, `partly`, with an optional short remark: `partly (PDF)`. An empty field means that nobody has checked yet and shows as "?".
- `special`: something which hardly any other emulator has. Shown in the popup at the name.
- `note`: shown in the popup at the name, below the links. `**bold**` and `[links](https://...)` work.

If a value differs by system, processor or kind of Mac, add the exceptions after the general value: `yes; linux: no; macos+aarch64: partly`. The value with the most fitting conditions counts.

## changelog.md
Only changes to the data in `emulators.csv` that visitors should know about: new emulators and changed features. Mere updates of `last_activity` and changes to the page itself do not belong here. The newest day comes first, as `## 2026-12-30`, followed by one line per change which starts with `- `. Name the version of the emulator which brought the change, or the date of the source code if it has no releases. `**bold**` and `[links](https://...)` work.

## License
[GNU General Public License, version 3](LICENSE)
