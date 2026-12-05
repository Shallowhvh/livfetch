<p align="center">
  <img src="livfetch/assets/banner.svg" alt="livfetch · Olivia Rodrigo Edition" width="960">
</p>

<p align="center"><strong>A brutally beautiful system information tool inspired by Olivia Rodrigo. 💜</strong></p>

<p align="center">
  <a href="https://github.com/Shallowhvh/livfetch/actions/workflows/livfetch.yml"><img src="https://github.com/Shallowhvh/livfetch/actions/workflows/livfetch.yml/badge.svg" alt="Cross-platform tests"></a>
  <a href="https://github.com/Shallowhvh/livfetch/releases/latest"><img src="https://img.shields.io/github/v/release/Shallowhvh/livfetch?color=9d73db&amp;label=release" alt="Latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-664294" alt="MIT license"></a>
</p>

## Pick an era

### GUTS · default

Silver stars surround violet letter charms, with a scuffed frame around the hardware readout.

<p><img src="https://github.com/Shallowhvh/livfetch/releases/latest/download/guts.png" alt="GUTS in XTerm, with purple G U T S charms and live system information" width="900"></p>

### SOUR

A lavender sticker sheet holds a butterfly, pink hearts and a scattering of pastel sparkles.

<p><img src="https://github.com/Shallowhvh/livfetch/releases/latest/download/sour.png" alt="SOUR in XTerm, with a pastel butterfly and heart sticker sheet beside live system information" width="900"></p>

### VAMPIRE

A silver moon and a bat fill an ivory gothic window edged in blood red.

<p><img src="https://github.com/Shallowhvh/livfetch/releases/latest/download/vampire.png" alt="VAMPIRE in XTerm, with a red gothic window framing a moon and bat beside live system information" width="900"></p>

The screenshots are captured from livfetch running in XTerm with Fastfetch on a Linux GitHub Actions runner. The release workflow attaches all three captures after the test matrix passes.

## Install

Install **Fastfetch 2.72.0 or later**, then download the livfetch archive for your platform from the [latest release](https://github.com/Shallowhvh/livfetch/releases/latest). Keep the extracted `bin/` and `livfetch/` directories together.

### Windows

```powershell
winget install --exact --id Fastfetch-cli.Fastfetch
```

Open a fresh Windows Terminal tab after installing Fastfetch. Extract `livfetch.zip` to a permanent directory and open PowerShell in the extracted folder containing `bin/`.

```powershell
$env:Path = "$(Resolve-Path .\bin);$env:Path"
livfetch
```

To make the command available in new terminals, add the same absolute `bin` directory to your user **Path** in Windows Environment Variables. If Windows blocks the downloaded PowerShell script, use `Unblock-File -LiteralPath .\livfetch\launch.ps1` from the extracted folder.

### macOS and Linux

On macOS, install Fastfetch with `brew install fastfetch`. On Linux, use your distribution's package or install an appropriate [upstream release](https://github.com/fastfetch-cli/fastfetch/releases/latest) if your package is older than 2.72.0.

From the directory containing the downloaded `livfetch.tar.gz`:

```sh
mkdir -p "$HOME/.local/share"
tar -xzf livfetch.tar.gz -C "$HOME/.local/share"
export PATH="$HOME/.local/share/livfetch/bin:$PATH"
livfetch
```

Add the `export PATH` line to your shell profile for future sessions. You can also run `bin/livfetch` directly from an extracted archive or Git checkout. If your archive tool drops the executable bit, run `chmod +x bin/livfetch` once.

### Uninstall

Remove the livfetch `bin` entry from your user Path or shell profile, then delete the extracted livfetch directory. livfetch loads its own theme through Fastfetch's `--config` option. Your regular Fastfetch configuration and installation are independent.

## Usage

```sh
livfetch
livfetch --era sour
livfetch --era guts
livfetch --era vampire
livfetch --era random
livfetch --help
livfetch --version
```

Pass a local photo with `--photo`. Use the protocol your terminal supports. Sixel is the default when a photo is supplied.

```sh
livfetch --era sour --photo "my photo.png" --image-protocol kitty
livfetch --era vampire --photo "my photo.jpg" --image-protocol iterm
```

Image rendering depends on the terminal and the Fastfetch build. For example, use the iTerm protocol in iTerm2, Kitty graphics in kitty, or Sixel in a Sixel-enabled terminal. On Linux, Fastfetch needs ImageMagick support for its Sixel and Kitty renderers. See the [Fastfetch image documentation](https://github.com/fastfetch-cli/fastfetch/wiki/Logo-options) for protocol details. The release contains original text artwork and no photos.

## Compatibility

| Platform | Launcher | Fastfetch version in CI |
| --- | --- | --- |
| Windows x64 | Windows PowerShell 5.1 via `livfetch.cmd` | 2.72.0 |
| macOS Apple Silicon and Intel | POSIX shell | 2.72.0 |
| Linux x64 | POSIX shell | 2.72.0 |

Use a dark terminal with ANSI truecolor for the intended palettes. livfetch shows the OS, uptime, CPU, GPU, RAM, connected display resolution and refresh rate, and disk usage reported by Fastfetch. Headless hosts, VMs and some desktop stacks can report limited GPU or display details.

## Credits

Built on [Fastfetch](https://github.com/fastfetch-cli/fastfetch) by Linus Dierheimer, Carter Li and the Fastfetch contributors. The upstream [MIT license](LICENSE) covers the source and its copyright notices.

livfetch is an unofficial fan project. It is unaffiliated with and unendorsed by Olivia Rodrigo, her team, or her label.
