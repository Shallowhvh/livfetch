$ErrorActionPreference = 'Stop'

function Stop-Livfetch {
    param([string]$Message, [int]$Status = 2)
    [Console]::Error.WriteLine("livfetch: $Message")
    exit $Status
}

if ($args.Count -eq 1 -and $args[0] -ceq '--help') {
    Get-Content -LiteralPath (Join-Path $PSScriptRoot 'help.txt')
    exit 0
}
if ($args.Count -eq 1 -and $args[0] -ceq '--version') {
    'livfetch ' + (Get-Content -LiteralPath (Join-Path $PSScriptRoot 'VERSION') -Raw).Trim()
    exit 0
}

$options = @{}
for ($index = 0; $index -lt $args.Count; $index += 2) {
    $option = $args[$index]
    if ($option -cnotin @('--era', '--photo', '--image-protocol')) {
        Stop-Livfetch "unknown option '$option'. See livfetch --help."
    }
    if ($options.ContainsKey($option)) {
        Stop-Livfetch "duplicate option '$option'."
    }
    $value = $args[$index + 1]
    if (!$value -or $value.StartsWith('--')) {
        Stop-Livfetch "$option requires a value."
    }
    $options[$option] = $value
}

$eras = @('sour', 'guts', 'vampire')
$era = 'guts'
if ($options.ContainsKey('--era')) {
    $era = $options['--era']
    if ($era -ceq 'random') {
        $era = Get-Random -InputObject $eras
    }
    if ($era -cnotin $eras) {
        Stop-Livfetch "unknown era '$era'. Choose sour, guts, vampire, or random."
    }
}

$theme = Join-Path (Join-Path $PSScriptRoot 'themes') $era
$fastfetchArgs = @('--config', "$theme.jsonc")
$protocol = $options['--image-protocol']
if ($protocol -and !$options.ContainsKey('--photo')) {
    Stop-Livfetch '--image-protocol requires --photo.'
}

if ($options.ContainsKey('--photo')) {
    if (!$protocol) { $protocol = 'sixel' }
    if ($protocol -cnotin @('sixel', 'kitty', 'iterm')) {
        Stop-Livfetch "unknown image protocol '$protocol'. Choose sixel, kitty, or iterm."
    }
    $photo = Get-Item -LiteralPath $options['--photo'] -ErrorAction SilentlyContinue
    if ($photo -isnot [IO.FileInfo]) {
        Stop-Livfetch "photo file not found: $($options['--photo'])"
    }
    # Windows PowerShell can give Fastfetch a pipe even in an interactive terminal.
    $fastfetchArgs += @('--pipe', 'false', '--logo-type', $protocol, '--logo', $photo.FullName, '--logo-width', '29')
    if ($protocol -ceq 'iterm') {
        $fastfetchArgs += @('--logo-height', '15', '--logo-preserve-aspect-ratio', 'true')
    }
} else {
    $fastfetchArgs += @('--file', "$theme.txt")
}

$fastfetch = Get-Command fastfetch.exe -CommandType Application -ErrorAction SilentlyContinue |
    Select-Object -First 1
if (!$fastfetch) {
    Stop-Livfetch 'Fastfetch is missing from PATH. Install Fastfetch 2.72.0 or later.' 127
}

& $fastfetch.Source @fastfetchArgs
exit $LASTEXITCODE
