#!/bin/sh
set -eu

system=$(command -p uname -sn)
effective_user=$(command -p id -un)
local_time=$(command -p date '+%Y-%m-%dT%H:%M:%S%z')
printf 'System (OS and host): %s\nEffective user: %s\nLocal time: %s\n' "$system" "$effective_user" "$local_time"
