# login-animals-linux

Friendly animals that greet you each time you open a Linux / WSL terminal.
Choose one animal at a time, in **line art** or **filled pixel art** (24-bit colour).

Animals: axolotl (Pip), nautilus (Nemo), bear, bunny, cat, cow, dog, owl, penguin, turtle, whale.

## Install

```bash
git clone https://github.com/arorarishi/login-animals-linux.git
cd login-animals-linux
./install.sh                 # just you (hooks ~/.bashrc / ~/.zshrc)
sudo ./install.sh --system   # all users (/etc/profile.d)
```

Open a new terminal to see your animal. `./uninstall.sh` removes it.

## Use

    greet-animal pick                  # menu to choose your animal
    greet-animal set whale             # or any animal name, or "random"
    greet-animal style filled          # pixel art; "ascii" for line art
    greet-animal preview owl filled    # look without changing your choice
    greet-animal preview-all filled
    greet-animal message "Have a great day!"
    greet-animal off | on
    greet-animal status

Settings live in `~/.config/greet-animals/config`. `COLOR` is reserved for a coming colour feature.
The filled style needs `python3` and a terminal with 24-bit colour (Windows Terminal works).

## Add your own animal

- Line art: a plain-text file in `animals/` (e.g. `animals/fox.txt`).
- Filled: a `.px` file in `animals-filled/` with the same name: palette lines
  (`X=r,g,b`), a blank line, then a grid of those letters (`.` = transparent).
  Every 2 grid rows become 1 terminal line.

Re-run the installer after adding animals.

## Pip & Nemo animated greeter

[`pip-and-nemo/`](pip-and-nemo/) has the original animated axolotl & nautilus greeter
(gills flick, Pip blinks, Nemo bobs, bubbles rise) with system info and a coding tip.
It is a separate greeter; install one or the other, or both.

## License

MIT
