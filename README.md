# Cherry Blossom Terminal Animation

A terminal animation of falling cherry blossom petals for macOS and Linux. Pressing any key exits the animation and returns to the shell.

![Demo](Demo.gif)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/a-polle/cherry-blossom-terminal.git
   cp cherry-blossom-terminal/cherry_blossom.py ~/cherry_blossom.py
   ```

2. Add the animation to your shell config:

   **Zsh (`~/.zshrc`):**
   ```bash
   if [[ -t 1 && -z "$TMUX" && -z "$SSH_CLIENT" ]]; then
       python3 ~/cherry_blossom.py
   fi
   ```

   **Bash (`~/.bashrc`):**
   ```bash
   if [[ -t 1 && -z "$TMUX" && -z "$SSH_CLIENT" ]]; then
       python3 ~/cherry_blossom.py
   fi
   ```

3. Reload your shell:
   ```bash
   source ~/.zshrc  # or ~/.bashrc
   ```

## Snow and word rain

Run either theme from the checkout with Python 3.8 or newer in a UTF-8 terminal.

```sh
python3 themes.py snow
python3 themes.py words
```

Snowflakes drift as they fall. Word rain uses English, Japanese, Russian and German. The colors identify each language. Both themes adjust to terminal resizing and return to the previous screen on a keypress. For a startup theme, copy `themes.py` alongside `cherry_blossom.py` and use `python3 ~/themes.py snow` or `python3 ~/themes.py words` in the shell block above.

Run `python3 -B -m unittest -v` to check all three animations in a pseudo-terminal.

## Configuration

Adjust settings directly in `~/cherry_blossom.py`:
- `Colors.PINK`: Petal color ANSI code.
- `PinkDot.speed_x`, `PinkDot.speed_y`: Fall speed and angle.
- `PinkDot.char`: Petal character (default `●`).

## Uninstall

Remove the block from `~/.zshrc` or `~/.bashrc` and delete the script:
```bash
rm ~/cherry_blossom.py
```

## License

MIT
