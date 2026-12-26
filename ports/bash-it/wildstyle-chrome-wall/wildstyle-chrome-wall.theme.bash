# Wildstyle Chrome Wall for Bash-it. Copyright (c) 2026 HexRelic. MIT License. https://github.com/HexRelic/wildstyle
_wildstyle_prompt() {
  _wildstyle_code=$?; local git=''
  _wildstyle_b=$(git symbolic-ref --short HEAD 2>/dev/null) && git='\[\e[38;2;255;255;255;1;48;2;179;0;94m\] $_wildstyle_b \[\e[0m\]'
  if [ $_wildstyle_code -eq 0 ]; then PS1='\[\e[38;2;255;255;255;1;48;2;68;105;0m\] ✶ \w \[\e[0m\]'"$git"'\n\[\e[38;2;179;0;94;1m\]➤\[\e[0m\] '
  else PS1='\[\e[38;2;255;255;255;1;48;2;68;105;0m\] ✶ \w \[\e[0m\]'"$git"' \[\e[38;2;11;16;38;1;48;2;255;255;255m\] buffed, $_wildstyle_code \[\e[0m\]\n\[\e[38;2;179;0;94;1m\]✗\[\e[0m\] '; fi
}
safe_append_prompt_command _wildstyle_prompt
