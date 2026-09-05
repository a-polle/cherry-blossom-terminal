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
