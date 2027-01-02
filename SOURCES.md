# Where to find information about the emulators

For everyone who updates `emulators.csv`, people and AI agents alike, so that nobody has to start from scratch. The format of the data is described in the [README](README.md). Please keep this file up to date, see [After an update](#after-an-update).

## Checking for changes
1. The links of an emulator are in the column `links`. `SOURCES.md` only adds what is not obvious.
2. Look for releases which are newer than the one under "Checked" below, and for commits since then. Read the release notes and changelog first, then the documents named below, and the source code only for what is still open.
3. The table describes what can be downloaded. Something which is only in the source code so far waits for the next release, unless there are no releases at all.
4. Fill in only what a source says. Leave a field empty if nothing is known; `no` needs a source as well, such as a list of what is missing, or source code without any trace of the feature. Do not copy features from the emulator a fork is based on without checking.
5. Many of these projects are written with AI and change daily. Plans, to-do lists and notes for agents (`plan.md`, `TODO.md`, `docs/planning`) describe wishes, not features.

The workflow "New releases" does step 2 for releases every day: it runs `check-releases.py` and lists the emulators with a release newer than their newest line in `updates.csv` in an [issue](https://github.com/Korkman/mac-emulator-finder/issues?q=label%3Anew-releases). Start there. It does not notice:
- changes without a release, so emulators with a "–" below mostly have to be checked by hand
- PCE, PearPC, Advanced Mac Substitute, the stable version of Mini vMac and the apps in the Play Store, which are published elsewhere
- releases without downloads
- builds of BasiliskII and SheepShaver, because the forum cannot be read from GitHub's servers. Running `check-releases.py` on your own computer checks them, but GitHub allows only 60 requests per hour without a `GH_TOKEN`.

### Ways to get at it
- GitHub's API allows 60 requests per hour without a login, and 10 searches per minute. These do not count: `https://github.com/OWNER/REPO/releases.atom`, `commits.atom`, `releases/expanded_assets/TAG` (the list of downloads) and `https://raw.githubusercontent.com/OWNER/REPO/HEAD/FILE`.
- To search a project, use `git clone --depth 1 --filter=blob:limit=400k`. For the history alone, use `git clone --bare --filter=tree:0`.
- One search request can return the stars and creation dates of several projects: `https://api.github.com/search/repositories?q=repo:A/B+repo:C/D+fork:true`. The query can have about 250 characters.
- `update-activity.py` updates `last_activity` and `stars`. It needs more requests than are allowed without a login, so it is better left to the monthly workflow.
- The forum's `search.php` refuses scripts, but `viewforum.php?f=...` and `viewtopic.php?t=...` work.

## Finding new emulators
- [2026 Emulator Rollup](https://www.emaculation.com/forum/viewtopic.php?t=12844) in the E-Maculation forum. New posts at its end name new projects.
- The forum's sections: [General](https://www.emaculation.com/forum/viewforum.php?f=1), [Basilisk II](https://www.emaculation.com/forum/viewforum.php?f=6), [Mini vMac and others](https://www.emaculation.com/forum/viewforum.php?f=7), [SheepShaver](https://www.emaculation.com/forum/viewforum.php?f=20), [QEMU](https://www.emaculation.com/forum/viewforum.php?f=34), [DingusPPC](https://www.emaculation.com/forum/viewforum.php?f=38).
- GitHub search, sorted by the last update: `macintosh emulator`, `"mac os" emulator classic`, `sheepshaver`, `basilisk ii`, `minivmac`, `68k mac emulator`, `powerpc mac emulator`, `quadra emulator`, `dingusppc`, `topic:classic-mac`, each with `pushed:>DATE`. Last done on 2027-01-02.
- The blog [allaboutken.com](https://www.allaboutken.com/) by the author of SheepStation writes about new Mac OS 9 emulators.

### Looked at and left out
Look again only if the reason may have changed.

| Reason | Projects |
|---|---|
| For microcontrollers, consoles and other small devices | M5Tab-Macintosh, Cydintosh, esp32_mac, esp32mac 1–3, pico-mac (also the one of DnCraptor), picocalc-umac, frank-mac, BasiliskII-ESP32-S31, Mini vMac for DS, Wii, PSP, PS2 and Kindle |
| For old or rare systems | Classicus (Mac OS X 10.5 and 10.6), ShapeShifter and Execintosh (Amiga), BasiliskII_Morphos |
| Only a fixed selection of programs | macemu.com (andrewnakas/macemu), statico/classic-mac |
| No release yet | MacLoom, macos9rpi, cloudkey-basilisk, Project-Aurum, MacEMUs (retrochristian5000), Mini_vMac_ARM, bare-metal Mini vMac (forum thread [12876](https://www.emaculation.com/forum/viewtopic.php?t=12876)) |
| Apple's ROM is in the project | MacEmu (cuey78) |
| No source that Mac OS runs, no release since 2022 | Limbo (QEMU for Android; the version for PowerPC is from 2021) |
| Only for another system | Rhapsody-Emulator (EastCation) |
| Only a build or a plain copy of another emulator | Basilisk2-haiku64, macemu of NearlyTRex and hghpublic, snow of garrettjwilke, systemless of iSynic, Behistun of adespoton |
| Not for programs of the user's choice, or not an emulator | mosrun (developer tools), Pomme and Centris (for porting programs), Heracles |
| Only scripts around another emulator | QemuMac |
| Other computers | Lisa, NeXT, Apple IIGS, Apple Network Server (cat7/ANS-rom), Intel Macs (VirtualIntel, cat7/MacPro-opencore), modern macOS (zxcv859500/macemu) |
| Not developed any more, never finished | Mace (MaddTheSane/Mace) |

Not examined closely yet: rsemu (its releases have no downloads).

## The emulators
"Checked" is the newest release whose changes are in the table. "–" means that there are no releases, or none that say anything about the state of the project; use the commits since the date instead. All were checked on 2026-12-30, the ones marked with * on 2026-12-31, those with ** on 2027-01-01, those with *** on 2027-01-02. File names are paths in the project on GitHub.

### Based on BasiliskII and SheepShaver
Many of these still contain the README, `TECH` and settings pages of the original. They say nothing about the fork.

| Emulator | Checked | Where to look |
|---|---|---|
| BasiliskII, SheepShaver | – | The builds are announced in the forum: BasiliskII for [Windows](https://www.emaculation.com/forum/viewtopic.php?t=5282) and [macOS](https://www.emaculation.com/forum/viewtopic.php?t=7361), SheepShaver for [Windows](https://www.emaculation.com/forum/viewtopic.php?t=5325) and [macOS](https://www.emaculation.com/forum/viewtopic.php?t=7360). The releases on GitHub are from 2020. |
| BII-cat7, SS-cat7 | 2026-12-22 | `README.md`, forum threads [12859](https://www.emaculation.com/forum/viewtopic.php?t=12859) and [12850](https://www.emaculation.com/forum/viewtopic.php?t=12850) |
| ShapeShiftShaver, BII-SSS | r95 *** | `docs/manual.txt`, `docs/release-notes/` |
| Cockatrice III | v05_g | `README`, `ChangeLog` |
| Basilisk68k | v3.4 *** | `docs/user_manual.md`, and the forum threads [12856](https://www.emaculation.com/forum/viewtopic.php?t=12856) for release notes and [12866](https://www.emaculation.com/forum/viewtopic.php?t=12866) for the AppImage |
| Beige Box (peatlabs) | v0.1-test1 *** | `BEIGE_BOX.md` in the branch `midi-mac`, which can be newer than the release |
| Chameleon | chameleon-1.1 | `Chameleon/README.md`, forum thread [12870](https://www.emaculation.com/forum/viewtopic.php?t=12870). The project is called macemu and its other releases are not Chameleon. |
| BII-rcarmo, SS-rcarmo | v1.0.5 | `README.md`, `JIT-STATUS.md` |
| BII-RandoOnSteam, SS-RandoOnSteam | 0.1 | `README.md`, forum thread [12816](https://www.emaculation.com/forum/viewtopic.php?t=12816) |
| SheepRazor | v0.3.1 | `README.md` |
| Blue | v2026.12.11 * | `docs/guide.md`, `docs/printing.md`, `docs/shared-folder.md`, `docs/input.md`, `docs/3d.md`, `docs/releases/` |
| SheepStation | v1.0.0-rc.5 * | `CHANGELOG.md`, `docs/FAQ.md`, `docs/RELEASE-NOTES.md`, `SheepShaver/docs/USER-HANDBOOK.md`; about other forks: `docs/FORK-ECOSYSTEM.md` |
| PocketShaver, PocketShaverX | 1.0b20-jit, X-0.1b1 | `README.md`, forum threads [11719](https://www.emaculation.com/forum/viewtopic.php?t=11719) and [12860](https://www.emaculation.com/forum/viewtopic.php?t=12860). PocketShaverX is the branch `os-x`, its releases start with `X-`. |
| PocketBasilisk | – | `README.md` (`docs/PocketShaver-README.md` is that of the original) |
| Okapia | – | `docs/preferences.md`, `docs/topics/`, `docs/project/known-issues.md` |
| MacPhoenix | – | `README.md`, `docs/Networking.md`, `docs/JsonConfig.md`, forum thread [12863](https://www.emaculation.com/forum/viewtopic.php?t=12863) |
| macintosh.js | v1.2.0 | `README.md`, `src/renderer/help.html` |
| RPi-Mac | v0.7.0 * | `README.md`, `CHANGELOG.md`; images on [pimac.net](https://pimac.net/) |

### Emulators of real models
| Emulator | Checked | Where to look |
|---|---|---|
| Snow | v1.6.0 | `docs/src/manual/` |
| Naga68k | v1.0 *** | `user-guide.md`, forum thread [12877](https://www.emaculation.com/forum/viewtopic.php?t=12877) |
| Bloodmac | v0.4.6 *** | `README.md`, `CHANGELOG.md`. `BACKLOG.md` also contains plans. |
| maxivmac | – *** | `README.md`, `docs/features/` (some of these are only plans, see "Status") |
| Clock Signal | 2026-12-17 *** | `README.md`, the release notes; the Mac is in `Machines/Apple/Macintosh/`. Most releases are about other computers. |
| Mini vMac | 37.03 | [Homepage](https://www.gryphel.com/c/minivmac/) for the stable version, `README.md` for the community version |
| Mini vMac for iOS | v2.6 * | `README.md` |
| Mini vMac for Android | v1.7.2 * | No documentation. The apps in the Play Store are newer than the releases; versions are in `minivmac/build.gradle`, features in `minivmac/src/main/java/`. |
| CRTRetroDevices | v1.0 ** | `README.md`, and for the Mac `devices/CRTVMac/README.md` (`README.txt` there is that of Mini vMac). Listed as CRTVMac until that project was removed on 2027-01-01. |
| µvMac | – | `README.md`, `docs/options.html` |
| izmac | v1.6.0 * | `doc/manual.md`, `doc/options.md`, `doc/controls.md`, `doc/printing.md`, `doc/ethernet.md`, `doc/appletalk.md`; for Android `frontend/android/README.md` |
| POM68K | v0.3.7 | `README.md`, `CHANGELOG.md`, `STATUS.md` |
| Livadix | v0.37.27 | `README.md`, `docs/CHANGELOG.md`, `docs/NOTES.md` |
| sdlmac 1, 2, 3 | – ** | `README.md` of each of the three projects, and the finished items in `TODO.md`, which are newer than the README. Parts are in rlucencic/sdlemu and rlucencic/esp32emu, which they include. |
| OpenMac | v0.7.5 * | `README.md`; the menus are in `gui/MainWindow.xaml` |
| Macxine | Macxine-0.1.0 * | `README.md`, `COMMAND_LINE.md` |
| HappyMac | dev (1.0.2) * | `status.md` for the models, `README.md`. The tags `stable` and `dev` move to newer versions. |
| Macintosh LC | v1.2 *** | `documents/usage.md`, `documents/limits.md`, `documents/validation.md` |
| PiMac | v0.6 * | `README.md` |
| uMac | – | `README.md` |
| Shoebill | 0.0.5 | `README.md` |
| PCE | 0.2.2 | [Homepage](http://www.hampa.ch/pce/); `NEWS` in the source archive |
| MAME | mame0289 | [Release notes](https://www.mamedev.org/). The Macs are in `src/mame/apple/`. |
| DingusPPC | Alpha105 | `README.md`, forum thread [12740](https://www.emaculation.com/forum/viewtopic.php?t=12740) for the AppImage |
| PowerMacEmulator | v0.2.0 | `README.en.md` |
| PowerMac | v1.0.0 (beta 11) * | `README.md` |
| OpenPowerMac | v0.0.3 | `README.md`, `packaging/README.txt` |
| BeigeBox | v0.0.6 * | `README.md` |
| RustyPPC | v0.1.0-alpha.1 | `README.md` |
| PearPC | – | `README.md`, `ChangeLog` |
| Ptolemy | v1.0-gold | `README.md`, `docs/systems.md`, forum thread [12836](https://www.emaculation.com/forum/viewtopic.php?t=12836) |
| Ptolemy-Ports | p18 *** | `.github/README.md` for the state on each system, `docs/manual.txt`, `docs/release-notes/`, forum thread [12871](https://www.emaculation.com/forum/viewtopic.php?t=12871) |
| vBlub | v1.0.0-beta.2 * | `README.md` ("What works"), `docs/RELEASE-1.0.md` |
| G4MDD Emu | release-1.1 (0.1.1) * | `README.md`, and `firewire/readme.txt` in the download. The source code is not published, but the help text in `g4mdd-emu.exe` (`strings`) names all settings. |
| Granny Smith | v0.11.0 *** | `README.md` ("Known Limitations"), `docs/user/`, `CHANGELOG.md` |

### Based on QEMU, or collections
| Emulator | Checked | Where to look |
|---|---|---|
| QEMU | v11.2.0 | [Documentation of the PowerPC Macs](https://www.qemu.org/docs/master/system/ppc/powermac.html) and [of the 68k Mac](https://www.qemu.org/docs/master/system/target-m68k.html) |
| QEMU-cat7 | 2026-12-26 (Power Mac), 2027-01-01 (68k) ** | `Readme-m68k.txt` and its like in the downloads, the release notes of cat7/qemu and cat7/m68k-rom, forum threads [12805](https://www.emaculation.com/forum/viewtopic.php?t=12805) (Windows) and [12803](https://www.emaculation.com/forum/viewtopic.php?t=12803) (macOS). The documents in these projects are those of QEMU. |
| UTM | v5.0.9 | [Documentation](https://docs.getutm.app/) |
| ClassicMac | v6.0.1 | `docs/manual/`, `CHANGELOG.md` |
| RetroBoot | v7.7.4 | `docs/manual/`, `docs/guide/` |
| ppcosxkvm | 2026-11-20 *, Windows: v1.0.1-windows * | `docs/USAGE.md`, `docs/GETTING-STARTED.md`; for Windows the `README.md` and `docs/WINDOWS.md` of CIRE328/QEMU-MacOSPPC-Windows-Sound-3D |
| BMMacintosh | v0.4.2 | `docs/USER_GUIDE.md`, `CHANGELOG.md` |
| Infinite Mac | – ** | `README.md`, `CHANGELOG.md`, [Infinite Mac blog posts](https://blog.persistent.info/search/label/Infinite%20Mac). Its releases contain only disk images. |
| Platinum | v0.1.0 * | `README.md`. v0.2.0 had no downloads. |

### Without Mac OS
| Emulator | Checked | Where to look |
|---|---|---|
| Behistun | 1.2.2 ** | `RELEASE_NOTES.md`, `docs/COMPATIBILITY.md`, `docs/CLASSIC.md` |
| Darling | – ** | [Documentation](https://docs.darlinghq.org/), [blog](https://blog.darlinghq.org/). The releases on GitHub are parts of the nightly builds. |
| Systemless | v0.151.0 ** | `CHANGELOG.md`, `README.md`. Most commits only add games to the website. |
| Executor | – | `README.md`, `docs/subsystems/` |
| ROMAW | v1.1.1 | `docs/runtime-guide.md`, `README.md`, forum thread [12841](https://www.emaculation.com/forum/viewtopic.php?t=12841) |
| Classetta | – | `docs/running-apps.md`, `README.md`; for the community version theeggcrusher2/Classetta-weekly, forum thread [12821](https://www.emaculation.com/forum/viewtopic.php?t=12821) |
| Advanced Mac Substitute | – | [Homepage](https://www.v68k.org/advanced-mac-substitute/). The project on GitHub contains much more than the emulator. |

## Active since
GitHub's date of creation is not enough if a project is older than its page there. Forks contain the history of the original back to 1999, so look for the first commit of the fork's author, or take the date when the project was created. These came from elsewhere:

- MAME: [first release](https://www.mamedev.org/history.html)
- PearPC, QEMU: Wikipedia
- Mini vMac: [registered at SourceForge](https://sourceforge.net/projects/minivmac/) on 2001-03-01
- PCE: `NEWS` in the archive of version 0.2.2
- Advanced Mac Substitute: the first commit of its processor, "v68k"
- Darling: the first commit of its author; the older ones come from another project

## After an update
- Change "Checked" here, also if nothing in the table had to change.
- Add new emulators to a table above, and those which were left out to "Looked at and left out".
- Add every new release to `updates.csv`, also those between the one under "Checked" and the newest. Keep the newest ten of each emulator.
- If a release needs no line there, for example because it is not the emulator, add it to `IGNORE` in `check-releases.py`. Otherwise it is reported every day.
- Fill in the column `added` for new emulators.
- Open the page locally and look at the changed emulators. Every line of the CSV file needs the same number of fields.
