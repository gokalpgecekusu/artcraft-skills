# lightcraft — How to operate

Source: this skill’s version-pinned documentation. Paths beginning with `references/` are relative to the skill root. References to headings in other sections refer to the linked sections in [SKILL.md](../SKILL.md).

## How to operate

<!-- os:macos -->
**Launch (macOS).** `open -a LightCraft` for the GUI, or the executable `LightCraft.app/Contents/MacOS/LightCraft` directly when you need flags. The installed binary answers `--version`.
<!-- os:end -->
<!-- os:windows -->
**Launch (Windows, PowerShell).** Run the executable in the install folder, with flags when you need them:

```powershell
$app = "$env:LOCALAPPDATA\Programs\ArtCraft\LightCraft\lightcraft.exe"   # all users: "$env:ProgramFiles\ArtCraft\LightCraft\lightcraft.exe"
& $app                                            # GUI
& $app --library "C:\path\to\library" --control 7980
& $app "C:\path\to\shoot"                         # positional paths are imported at launch
```

The default library is `LightCraft Library` in the user's Pictures known folder (usually `%USERPROFILE%\Pictures`; `LIGHTCRAFT_LIBRARY` overrides). `lightcraft.exe` is a window program, so `--help` and `--version` print nothing in the terminal (`apps/lightcraft/src/main.rs:20`).
<!-- os:end -->
<!-- os:linux -->
**Launch (Linux).** Start the installed app, with flags when you need them:

```sh
lightcraft                                              # GUI, deb or rpm install
lightcraft --library "$HOME/Pictures/My Library" --control 7980
lightcraft ./shoot                                      # positional paths are imported at launch
flatpak run ai.storyteller.lightcraft                   # Flatpak install
./lightcraft-0.24.0-linux-x86_64.AppImage               # AppImage
```

The default library is `LightCraft Library` in the folder the desktop names as Pictures (`$XDG_PICTURES_DIR` in `user-dirs.dirs`), else `~/Pictures/LightCraft Library`; `LIGHTCRAFT_LIBRARY` overrides.
<!-- os:end -->

Real flags, read from `app_command` in `apps/lightcraft/src/main.rs` and the launcher protocol in `apps/lightcraft/src/launch_profile.rs`:

```
lightcraft [OPTIONS] [FILES/FOLDERS…]      # positional paths are imported at launch
  --library DIR    open (or create) this library (env LIGHTCRAFT_LIBRARY; default: last library opened,
                   or a list with Settings ▸ General ▸ At launch: Ask me / Alt held; else LightCraft Library
                   in your Pictures folder)
  --no-demo        don't seed a new library with the procedural demo photos
  --memory         throwaway in-memory session (alias --demo); writes nothing
  --control PORT   serve the JSON-lines control channel on 127.0.0.1:PORT (Stable profile only)
  --no-update-check
                   skip the Stable release check at startup for this run; manual checks still work
  --launch-profile nightly-v1 --profile-root DIR --
                   Launcher/nightly protocol: select the nightly-v1 profile before startup; everything
                   after `--` is a file. Both tokens are required together and are refused as `=` forms;
                   the headless CLI rejects them with exit 2 (they belong to the app).
  --version, --help
```

Useful environment: `LIGHTCRAFT_LIBRARY`, `LIGHTCRAFT_CONTROL_PORT`, `LIGHTCRAFT_CONFIG_DIR` (isolated settings/logs/model profile), `LIGHTCRAFT_LANGUAGE=de|ja|zh-hans|…`, `LIGHTCRAFT_GPU_BACKEND=dx12|vulkan|metal|auto|off`, `LIGHTCRAFT_GPU=0`, `LIGHTCRAFT_LOG=info|debug` / `RUST_LOG`, `LIGHTCRAFT_MEMORY_MB`, `LIGHTCRAFT_NO_PREFS`, `LIGHTCRAFT_NO_NATIVE_MENU`, `LIGHTCRAFT_SAM3_DIR|_MIRRORS|_TOKEN|_REMOTE`, `LIGHTCRAFT_DEFRINGE_MODELS`, `LIGHTCRAFT_LENSFUN_DIR|_URL`, `LIGHTCRAFT_CAMERA_PROFILES`, `LIGHTCRAFT_FACE_MODELS`, `LIGHTCRAFT_DENOISE_MODELS|_URL|_TOKEN`, `LIGHTCRAFT_HDR_DISPLAY=0`, `LIGHTCRAFT_FPS=1`, `LIGHTCRAFT_PROFILE=1`, `LIGHTCRAFT_BUILD_CHANNEL` (`apps/lightcraft/src/{main,launch_profile}.rs`; other env vars in `crates/engine` and `crates/segment`). Logs go to the settings folder's `logs/lightcraft.log`, rotated on each start.
<!-- os:windows -->

The settings folder is `%APPDATA%\LightCraft\`, and the map tile cache is `%LOCALAPPDATA%\LightCraft\Cache\` (`crates/engine/src/config.rs`). If you add `portable.txt` or `LightCraft.portable` beside the executables, both move to `LightCraftData\` beside them when that folder is writable (else `%APPDATA%\LightCraft`); the portable ZIP ships `portable.txt` already.
<!-- os:end -->
<!-- os:linux -->

The settings folder is `$XDG_CONFIG_HOME/lightcraft/`, or `~/.config/lightcraft/` when that variable is unset. The map tile cache is `$XDG_CACHE_HOME/lightcraft/`, or `~/.cache/lightcraft/` (`crates/engine/src/config.rs`). A Flatpak install keeps its data under `~/.var/app/ai.storyteller.lightcraft/`.
<!-- os:end -->
