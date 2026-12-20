#!/usr/bin/env bash
set -euo pipefail

: "${COPR_WEBHOOK_BASE:?Missing COPR webhook secret}"
changed=$(git diff --name-only --no-renames "${BEFORE:?}" HEAD -- '*.spec' '*.patch')
declare -A builds=()
failed=0

submit() {
    local package=$1 id
    id=$(curl -fsS --max-time 60 -X POST "$COPR_WEBHOOK_BASE/$package/")
    if [[ ! $id =~ ^[0-9]+$ ]]; then
        echo "::error::COPR did not return a build ID for $package"
        exit 1
    fi
    builds[$package]=$id
    echo "$package https://copr.fedorainfracloud.org/coprs/build/$id/"
}

# Keep the list in dependency order. A spec and its patches trigger one build.
defer_uvm=false
for pkg in qt6-qtquickeffectmaker ccls espresso-logic bluespec circt systemc uvm-systemc; do
    [[ -f $pkg.spec ]] || continue
    grep -Eq "^$pkg(\.spec|-.*\.patch)$" <<< "$changed" || continue
    if [[ $pkg == uvm-systemc && -n ${builds[systemc]:-} ]]; then
        defer_uvm=true
    else
        submit "$pkg"
    fi
done

while (( ${#builds[@]} )); do
    for pkg in "${!builds[@]}"; do
        state=$(curl -fsS --retry 4 --max-time 30 "https://copr.fedorainfracloud.org/api_3/build/${builds[$pkg]}" | jq -er .state)
        case $state in
            succeeded)
                echo "$pkg succeeded"
                if [[ $pkg == systemc && $defer_uvm == true ]]; then
                    submit uvm-systemc
                fi ;;
            failed|canceled|skipped|forked)
                echo "::error::$pkg ended with state $state"
                failed=1 ;;
            *) continue ;;
        esac
        unset 'builds[$pkg]'
    done
    if (( ${#builds[@]} )); then sleep 60; fi
done
exit "$failed"
