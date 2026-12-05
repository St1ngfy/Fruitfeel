#!/usr/bin/env bash
# Run Fly Navigator using the Webots Flatpak and its own Python runtime.
set -euo pipefail

usage() {
    echo "Usage: run-fedora.sh [pedestrian_v2|neural_validation|hazard_benchmark|urban_demonstration] [--gui]"
}

if [[ ${1:-} == --help || ${1:-} == -h ]]; then
    usage
    exit 0
fi
world=${1:-neural_validation}
case "$world" in
    pedestrian_v2|neural_validation|hazard_benchmark|urban_demonstration) ;;
    *) usage >&2; exit 2 ;;
esac

webots_args=(--batch --mode=fast --no-rendering)
case "${2:-}" in
    '') ;;
    --gui) webots_args=(--mode=realtime) ;;
    *) usage >&2; exit 2 ;;
esac
if (( $# > 2 )); then
    usage >&2
    exit 2
fi

demo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
repo=$(cd -- "$demo/../.." && pwd -P)
app=com.cyberbotics.webots

if ! command -v flatpak >/dev/null || ! flatpak info "$app" >/dev/null 2>&1; then
    echo 'Install Webots from Flathub with: flatpak install flathub com.cyberbotics.webots' >&2
    exit 1
fi

python_version=$(flatpak run --command=python3 "$app" -c     'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
numpy_version=2.2.6
cache=${XDG_CACHE_HOME:-"$HOME/.cache"}/fly-navigator
state=${XDG_STATE_HOME:-"$HOME/.local/state"}/fly-navigator
deps="$cache/numpy-$numpy_version-python-$python_version"
mkdir -p -- "$cache" "$state"
cache=$(realpath -- "$cache")
state=$(realpath -- "$state")
deps="$cache/${deps##*/}"

(
    flock 9
    if [[ ! -f "$deps/.ready" ]]; then
        if ! command -v uv >/dev/null; then
            echo 'Install uv and put it on PATH to set up the Webots Python dependencies.' >&2
            exit 1
        fi
        uv pip install --python-version "$python_version" --only-binary :all:             --target "$deps" "numpy==$numpy_version"
        touch -- "$deps/.ready"
    fi
) 9>"$cache/.install.lock"

if [[ "$world" == pedestrian_v2 ]]; then
    ui_dir=$(mktemp -d "$state/handle.XXXXXXXX")
    /usr/bin/python3 "$demo/webots/handle_window.py" "$ui_dir/live.sock" &
    viewer=$!
    trap 'kill "$viewer" 2>/dev/null || true; rm -f "$ui_dir/live.sock"; rmdir "$ui_dir"' EXIT
    flatpak run "--filesystem=$ui_dir" "--env=FLY_HANDLE_SOCKET=$ui_dir/live.sock" "--filesystem=$repo:ro" "--filesystem=$deps:ro" "--env=PYTHONPATH=$deps" \
        --env=PYTHONDONTWRITEBYTECODE=1 --env=OPENBLAS_NUM_THREADS=1 "$app" \
        --mode=realtime --stdout --stderr "$demo/webots/worlds/pedestrian_v2.wbt"
    exit $?
fi

run_dir=$(mktemp -d "$state/$world.XXXXXXXX")
log="$run_dir/recording.jsonl"
sandbox_args=(
    "--filesystem=$repo:ro"
    "--filesystem=$deps:ro"
    "--filesystem=$run_dir"
    "--env=PYTHONPATH=$deps"
    --env=PYTHONDONTWRITEBYTECODE=1
    --env=OPENBLAS_NUM_THREADS=1
    "--env=FLY_NAV_LOG=$log"
)
if [[ -n ${FLY_NAV_TRIALS:-} ]]; then
    trials=$(realpath -e -- "$FLY_NAV_TRIALS")
    sandbox_args+=("--filesystem=$trials:ro" "--env=FLY_NAV_TRIALS=$trials")
fi
for setting in FLY_NAV_SEED FLY_NAV_VLM_MODEL FLY_NAV_VLM_URL; do
    if [[ -v "$setting" ]]; then
        sandbox_args+=("--env=$setting=${!setting}")
    fi
done

echo "Webots recording: $log"
if ! flatpak run "${sandbox_args[@]}" "$app" "${webots_args[@]}" --stdout --stderr     "$demo/webots/worlds/$world.wbt"; then
    if [[ -f "$log.error" ]]; then
        cat -- "$log.error" >&2
    fi
    exit 1
fi

PYTHONPATH="$demo/src" python3 -B -m fly_navigator.webots_metrics "$log" |
    tee "$run_dir/summary.json"
echo "Benchmark summary: $run_dir/summary.json"
