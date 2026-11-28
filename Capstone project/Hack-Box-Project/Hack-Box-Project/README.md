# Hack Computer: Keyboard-Controlled Box

A Nand2Tetris Hack assembly project. The program repeatedly reads the keyboard and draws a rectangular area on the screen: black while a key is pressed, white when no key is pressed.

## Project files

- `Box.asm` — Hack assembly source.
- `Box.hack` — assembled 16-bit machine instructions (included for convenience; regenerate it before the demo).
- `assembler.py` — two-pass Hack assembler written in Python 3; no third-party packages required.
- `make_box.py` — generates `Box.asm` for a supplied K value.
- `Computer.hdl`, `CPU.hdl`, `Memory.hdl` — Hack computer hardware description files.

## Requirements

- Python 3
- Nand2Tetris tools (Hardware Simulator and CPU Emulator), available from https://www.nand2tetris.org/software

## Quick start (Windows / VS Code)

1. Open this folder in VS Code.
2. Open Terminal → New Terminal.
3. Generate the assembly program for K=41 (optional if keeping the supplied `Box.asm`):

   ```powershell
   python make_box.py 41
   ```

4. Assemble it:

   ```powershell
   python assembler.py Box.asm
   ```

   Expected success message: `OK: ... instructions -> Box.hack`.

5. Start `CPUEmulator.bat` from the Nand2Tetris `tools` folder.
6. In CPU Emulator, use **File → Load Program**, select this project's `Box.hack`, then click **Run**. The screen should show the box; press/release a key to switch its color.

## Hardware Simulator

The `.hdl` files describe the computer hardware; they are not opened in the CPU Emulator. To inspect/test the hardware, start `HardwareSimulator.bat` and load `Computer.hdl`. The Hack ROM program is the `Box.hack` output. If your simulator asks for a test script or reports a chip error, record the exact message; HDL simulator setup differs from loading/running a program in CPU Emulator.

## GitHub upload

Create a new GitHub repository (for example, `hack-box-computer`). In this folder, run:

```powershell
git init
git add README.md assembler.py make_box.py Box.asm Box.hack Computer.hdl CPU.hdl Memory.hdl
git commit -m "Add Hack box drawing project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with the URL of your own empty repository. Do not upload the Nand2Tetris tools folder; mention the official download link instead.

## Viva demo order

1. Explain the purpose: keyboard input controls the rectangle's color.
2. Run `python make_box.py 41` (optional) and explain K determines the starting screen row and width.
3. Run `python assembler.py Box.asm`; show the generated `.hack` file.
4. Load `Box.hack` in CPU Emulator and click Run.
5. Press/release a key and explain the keyboard check (`@KBD`, `D=M`) and the black/white branches.
6. Explain that the HDL files model the CPU, memory, and complete computer, while the assembler translates `.asm` into `.hack`.
