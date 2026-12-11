# Hex Editor

## Downloading and running
Theres 2 ways to download/run this, goto 1. for terminal method 2. for .app (double click application)

### 1.

If you don't have uv already run this command
```bash
brew install uv
```
If you dont have brew then run this command first:
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Then run
```bash
cd ~ && git clone https://github.com/juan-isreal/hex_editor.git && cd hex-editor
```
and whenever you want to run it do
```bash
uv run hex-editor
```
Also if theres ever any more dependencies in the future you can update your

### 2.

TODO

## Using

Unlike most Hex Editors you can insert as many newlines as you want and it wont affect the program
you can write your code like you would in a normal text editor (without syntax) except if your code doesnt evalulate to hex 
(if anything in the code isn't 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, a, b, c, e, f) then it'll crash or not save.

*for why newlines work and won't break the program goto the next header*
### Why newlines don't break it
As me, the creator, is a developer aswell who likes to DABBLE in hex code, I find it particularly annoying that Visual Studio Code's Hex Editor extension only lets you write 1 byte at a time and doesn't let you do newlines, except for every few bytes it forces one, and other hex editors i've seen just have you input hex I decided for my own hex editor I would do the simple thing and just remove newlines when you save.