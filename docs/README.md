# Masheen BF Playground — GitHub Pages

This directory contains the static web playground for the Masheen
Brainfuck interpreter. It is served via GitHub Pages.

## Live URL

Once Pages is enabled, the playground is at:

```
https://micha2718l.github.io/Masheen/
```

## Enabling GitHub Pages

1. Go to the repository on GitHub: `https://github.com/micha2718l/Masheen`
2. Click **Settings** → **Pages** (left sidebar)
3. Under **Source**, select **Deploy from a branch**
4. Branch: `master` (or whichever branch has the `docs/` folder), folder: `/docs`
5. Click **Save**
6. Wait ~60 seconds, then visit the URL above

## What's in the playground

- **Program browser** — tap any stdlib program to load it instantly
- **BF code editor** — live syntax highlighting with per-instruction colors
- **Run / Step / Reset** controls with a speed slider (from single-step to instant)
- **Tape visualizer** — all cells shown with decimal value + ASCII char, active cell highlighted in amber
- **Step-through debugger** — current instruction glows in the code view, step counter + PC + cell value shown in status bar
- **Breakpoints** — the `#` instruction pauses execution when running
- **Input/Output panes** — feed bytes to `,` instructions, see output in green

## Development

The playground is a single self-contained HTML file (`index.html`) with
no external dependencies, no build step, and no framework. Edit it
directly and open in a browser to preview.
