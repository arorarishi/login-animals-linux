<h1 align="center">login-animals-linux</h1>

<p align="center">
  <img src="images/pip-and-nemo.gif" width="480" alt="Pip the axolotl and Nemo the nautilus, animated">
</p>
<p align="center">
  <img src="images/whale.gif" width="200" alt="whale, animated">
  <img src="images/cat.gif" width="200" alt="cat, animated">
  <img src="images/owl.gif" width="200" alt="owl, animated">
</p>

<p align="center">
  Friendly animals that greet you each time you open a Linux / WSL terminal.<br>
  Pick one animal at a time, in <b>filled pixel art</b> (24-bit colour) or classic <b>line art</b>.
</p>

## What it looks like

Every time a terminal opens you get a greeting bubble and your chosen animal:

```
 ___________________________________
< Good evening, user!               >
< Saturday, 21 November 2026  22:19 >
< Have a splashing day!             >
 -----------------------------------
    \
     \
       \ | /
      ' \|/ '
     .-"""""-.     __
    /  o      `-._/ /
   |   \_)        _<
    \           ./ \_\
     `-.......-'
  ~~~~~~~~~~~~~~~~~~~~~~
```

That is the line-art style. With `greet-animal style filled` the animal is drawn in solid colour and animated instead. Both styles are shown below.

## The animals

Every animal comes in two styles. Pick one with `greet-animal set <name>`.

### Filled pixel art (animated)

`greet-animal style filled`. Each animal plays a short idle animation when the terminal opens
(blinks, tail flicks, flapping flippers, the whale's spout, rising bubbles), then settles.
Needs a terminal with 24-bit colour. `export GREET_NO_ANIM=1` shows only the still picture.

<table>
  <tr>
    <td align="center"><img src="images/axolotl.gif" width="240" alt="axolotl, animated"><br><b>axolotl · Pip</b><br><code>greet-animal set axolotl</code></td>
    <td align="center"><img src="images/nautilus.gif" width="240" alt="nautilus, animated"><br><b>nautilus · Nemo</b><br><code>greet-animal set nautilus</code></td>
    <td align="center"><img src="images/whale.gif" width="240" alt="whale, animated"><br><b>whale</b><br><code>greet-animal set whale</code></td>
  </tr>
  <tr>
    <td align="center"><img src="images/cat.gif" width="240" alt="cat, animated"><br><b>cat</b><br><code>greet-animal set cat</code></td>
    <td align="center"><img src="images/dog.gif" width="240" alt="dog, animated"><br><b>dog</b><br><code>greet-animal set dog</code></td>
    <td align="center"><img src="images/bunny.gif" width="240" alt="bunny, animated"><br><b>bunny</b><br><code>greet-animal set bunny</code></td>
  </tr>
  <tr>
    <td align="center"><img src="images/owl.gif" width="240" alt="owl, animated"><br><b>owl</b><br><code>greet-animal set owl</code></td>
    <td align="center"><img src="images/penguin.gif" width="240" alt="penguin, animated"><br><b>penguin</b><br><code>greet-animal set penguin</code></td>
    <td align="center"><img src="images/bear.gif" width="240" alt="bear, animated"><br><b>bear</b><br><code>greet-animal set bear</code></td>
  </tr>
  <tr>
    <td align="center"><img src="images/cow.gif" width="240" alt="cow, animated"><br><b>cow</b><br><code>greet-animal set cow</code></td>
    <td align="center"><img src="images/turtle.gif" width="240" alt="turtle, animated"><br><b>turtle</b><br><code>greet-animal set turtle</code></td>
  </tr>
</table>

### Line art

`greet-animal style ascii` (the default). Works in any terminal.

<table>
  <tr>
    <td align="center"><img src="images/axolotl-ascii.svg" width="240" alt="axolotl, line art"><br><b>axolotl · Pip</b></td>
    <td align="center"><img src="images/nautilus-ascii.svg" width="240" alt="nautilus, line art"><br><b>nautilus · Nemo</b></td>
    <td align="center"><img src="images/whale-ascii.svg" width="240" alt="whale, line art"><br><b>whale</b></td>
  </tr>
  <tr>
    <td align="center"><img src="images/cat-ascii.svg" width="240" alt="cat, line art"><br><b>cat</b></td>
    <td align="center"><img src="images/dog-ascii.svg" width="240" alt="dog, line art"><br><b>dog</b></td>
    <td align="center"><img src="images/bunny-ascii.svg" width="240" alt="bunny, line art"><br><b>bunny</b></td>
  </tr>
  <tr>
    <td align="center"><img src="images/owl-ascii.svg" width="240" alt="owl, line art"><br><b>owl</b></td>
    <td align="center"><img src="images/penguin-ascii.svg" width="240" alt="penguin, line art"><br><b>penguin</b></td>
    <td align="center"><img src="images/bear-ascii.svg" width="240" alt="bear, line art"><br><b>bear</b></td>
  </tr>
  <tr>
    <td align="center"><img src="images/cow-ascii.svg" width="240" alt="cow, line art"><br><b>cow</b></td>
    <td align="center"><img src="images/turtle-ascii.svg" width="240" alt="turtle, line art"><br><b>turtle</b></td>
  </tr>
</table>

<details>
<summary>Copy the line art as text</summary>

**axolotl**

```
   \\  .-------.  //
  =\\=/  o   o  \=//=
  =//=\    w    /=\\=
   //  '-.___.-'  \\
        /|   |\   ___
       (_|   |_)-'
```

**nautilus**

```
       .-----.
     .'  .-.  '.
    /   / @ \   \
   |   |  '-'  |  |
  o-\   \_____/  /
  //\'._______.-'
  /  \
```

**whale**

```
       \ | /
      ' \|/ '
     .-"""""-.     __
    /  o      `-._/ /
   |   \_)        _<
    \           ./ \_\
     `-.......-'
  ~~~~~~~~~~~~~~~~~~~~~~
```

**cat**

```
    /\_/\
   ( o.o )
    > ^ <
   /     \
  (|     |)
   (__|__)
```

**dog**

```
     __      _
   o'')}____//
    `_/      )
    (_(_/-(_/
```

**bunny**

```
    (\(\
    ( -.-)
    o_(")(")
```

**owl**

```
    ,___,
    (O,O)
    /)__)
   ==""===
```

**penguin**

```
      .---.
     / o o \
     \  v  /
    /'-----'\
   ( |     | )
    \|_____|/
     _/   \_
```

**bear**

```
    _     _
   (c).-.(c)
    / ._. \
  __\( Y )/__
 (_.-/'-'\-._)
    ||   ||
  _.' `-' '._
 (.-./`-'\.-.)
  `-'     `-'
```

**cow**

```
      (__)
      (oo)
   /-------\/
  / |     ||
 *  ||----||
    ^^    ^^
```

**turtle**

```
        _____     ____
      /      \  |  o |
     |        |/ ___\|
     |_________/
     |_|_| |_|_|
```

</details>

## Install

```bash
git clone https://github.com/arorarishi/login-animals-linux.git
cd login-animals-linux
./install.sh                 # just you (hooks ~/.bashrc / ~/.zshrc)
sudo ./install.sh --system   # all users (/etc/profile.d)
```

Open a new terminal to see your animal. `./uninstall.sh` removes it.

## Use

| Command | What it does |
|---|---|
| `greet-animal pick` | choose your animal from a menu |
| `greet-animal set whale` | choose directly (any animal name, or `random`) |
| `greet-animal style filled` | filled pixel art; `ascii` for line art |
| `greet-animal preview owl filled` | look at one without changing your choice |
| `greet-animal preview-all filled` | look at all of them |
| `greet-animal message "Have a great day!"` | add your own line to the bubble |
| `greet-animal off` / `on` | turn the greeting off or on |
| `greet-animal status` | show your current settings |

Settings live in `~/.config/greet-animals/config`. `COLOR` is reserved for a coming colour feature.
The filled style needs `python3` and a terminal with 24-bit colour (Windows Terminal works).

## Add your own animal

- **Line art:** a plain-text file in `animals/` (e.g. `animals/fox.txt`).
- **Filled:** a `.px` file in `animals-filled/` with the same name: palette lines
  (`X=r,g,b`), a blank line, then a grid of those letters (`.` = transparent).
  Every 2 grid rows become 1 terminal line.
- Optional: give it an idle animation in the `ANIM` table at the top of `render_px.py`.
- Run `python3 tools/make_images.py` to make its pictures and GIF for this README
  (`pip install pillow` first), then re-run the installer.

## Pip & Nemo animated greeter

[`pip-and-nemo/`](pip-and-nemo/) has the original animated axolotl & nautilus greeter
(gills flick, Pip blinks, Nemo bobs, bubbles rise) with system info and a coding tip.
It is a separate greeter; install one or the other, or both.

## License

MIT
