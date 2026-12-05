#!/bin/sh
# Run under xvfb-run with Fastfetch on PATH. The PNGs are XTerm window captures.
set -eu
output=$1
mkdir -p "$output"
for era in sour guts vampire; do
    marker=$(mktemp)
    title="livfetch-capture-$era"
    xterm -hold -T "$title" -geometry 96x19+0+0 -fa 'DejaVu Sans Mono' -fs 13 \
        -bg '#170F21' -fg '#F4ECFB' -xrm '*directColor: true' -xrm '*internalBorder: 22' \
        -e sh -c 'printf "$ livfetch --era %s\n\n" "$1"; bin/livfetch --era "$1"; printf %s "$?" > "$2"' sh "$era" "$marker" &
    terminal_pid=$!
    trap 'kill "$terminal_pid" 2>/dev/null || :; rm -f "$marker"' EXIT

    for attempt in $(seq 1 50); do
        [ ! -s "$marker" ] || break
        sleep 0.2
    done
    [ "$(cat "$marker")" = 0 ]
    window_id=$(xwininfo -name "$title" | awk '/Window id:/ {print $4; exit}')
    [ -n "$window_id" ]
    sleep 0.2
    import -window "$window_id" -strip "$output/$era.png"
    [ "$(identify -format '%k' "$output/$era.png")" -gt 12 ]
    kill "$terminal_pid"
    wait "$terminal_pid" 2>/dev/null || :
    rm "$marker"
    trap - EXIT
done
