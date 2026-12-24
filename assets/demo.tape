# Charmbracelet VHS script: https://github.com/charmbracelet/vhs
# Render locally:   vhs assets/demo.tape
# Or in CI:         Actions tab -> demo-gif -> Run workflow
# The replay script prints its own "$ claude ..." line, so the launch command is hidden.
Output assets/demo.gif

Set Shell "bash"
Set Theme "Catppuccin Mocha"
Set FontSize 22
Set Width 1200
Set Height 560
Set Padding 36
Set TypingSpeed 50ms

Hide
Type "clear && ./assets/demo.sh"
Enter
Sleep 100ms
Show

Sleep 11s
