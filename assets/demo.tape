# Charmbracelet VHS script: https://github.com/charmbracelet/vhs
# Render locally:   vhs assets/demo.tape
# Or in CI:         Actions tab -> demo-gif -> Run workflow
Output assets/demo.gif

Set Shell "bash"
Set Theme "Catppuccin Mocha"
Set FontSize 20
Set Width 1200
Set Height 520
Set Padding 32
Set TypingSpeed 50ms

Hide
Type "clear" Enter
Show

Type "./assets/demo.sh"
Sleep 400ms
Enter
Sleep 9s
