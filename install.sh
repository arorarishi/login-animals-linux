#!/usr/bin/env bash
# Install greet-animals.
#   ./install.sh           -> current user only (~/.local, hooks ~/.bashrc and ~/.zshrc)
#   sudo ./install.sh --system -> all users (/usr/local, /etc/profile.d)
set -e
SRC="$(cd "$(dirname "$0")" && pwd)"
MARK="# greet-animals"

if [ "${1:-}" = "--system" ]; then
  install -d /usr/local/share/greet-animals/animals /usr/local/share/greet-animals/animals-filled
  install -m644 "$SRC"/animals/*.txt /usr/local/share/greet-animals/animals/
  install -m644 "$SRC"/animals-filled/*.px /usr/local/share/greet-animals/animals-filled/
  install -m755 "$SRC/render_px.py" /usr/local/share/greet-animals/
  install -m755 "$SRC/greet-animal" /usr/local/bin/greet-animal
  cat > /etc/profile.d/greet-animals.sh <<'H'
# greet-animals: show login animal for interactive shells
case $- in *i*) command -v greet-animal >/dev/null && greet-animal ;; esac
H
  echo "Installed system-wide. Each user can run: greet-animal pick"
else
  install -d "$HOME/.local/share/greet-animals/animals" "$HOME/.local/share/greet-animals/animals-filled" "$HOME/.local/bin"
  install -m644 "$SRC"/animals/*.txt "$HOME/.local/share/greet-animals/animals/"
  install -m644 "$SRC"/animals-filled/*.px "$HOME/.local/share/greet-animals/animals-filled/"
  install -m755 "$SRC/render_px.py" "$HOME/.local/share/greet-animals/"
  install -m755 "$SRC/greet-animal" "$HOME/.local/bin/greet-animal"
  for rc in "$HOME/.bashrc" "$HOME/.zshrc"; do
    [ -f "$rc" ] || continue
    grep -q "$MARK" "$rc" && continue
    printf '\n%s\n[[ $- == *i* ]] && [ -x "$HOME/.local/bin/greet-animal" ] && "$HOME/.local/bin/greet-animal"  %s\n' "$MARK" "$MARK" >> "$rc"
    echo "Hooked into $rc"
  done
  echo "Installed for $USER. Choose your animal with: ~/.local/bin/greet-animal pick"
fi
