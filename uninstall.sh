#!/usr/bin/env bash
# Remove greet-animals (use --system for a system-wide install)
if [ "${1:-}" = "--system" ]; then
  rm -rf /usr/local/share/greet-animals /usr/local/bin/greet-animal /etc/profile.d/greet-animals.sh
else
  rm -rf "$HOME/.local/share/greet-animals" "$HOME/.local/bin/greet-animal"
  for rc in "$HOME/.bashrc" "$HOME/.zshrc"; do
    [ -f "$rc" ] && sed -i '/# greet-animals/d' "$rc"
  done
fi
echo "greet-animals removed. (Your config in ~/.config/greet-animals was kept.)"
