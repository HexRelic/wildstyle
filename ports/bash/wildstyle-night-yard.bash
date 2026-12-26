# Wildstyle Night Yard for Bash. Copyright (c) 2026 HexRelic. MIT License. https://github.com/HexRelic/wildstyle
if [ -z "$STARSHIP_SHELL" ]; then
  _wildstyle_prompt() {
    _wildstyle_code=$?; local git=''
    _wildstyle_b=$(git symbolic-ref --short HEAD 2>/dev/null) && git='\[\e[38;2;5;7;15;1;48;2;255;61;158m\] $_wildstyle_b \[\e[0m\]'
    if [ $_wildstyle_code -eq 0 ]; then PS1='\[\e[38;2;5;7;15;1;48;2;198;255;61m\] ✶ \w \[\e[0m\]'"$git"'\n\[\e[38;2;255;61;158;1m\]➤\[\e[0m\] '
    else PS1='\[\e[38;2;5;7;15;1;48;2;198;255;61m\] ✶ \w \[\e[0m\]'"$git"' \[\e[38;2;5;7;15;1;48;2;248;250;255m\] buffed, $_wildstyle_code \[\e[0m\]\n\[\e[38;2;255;61;158;1m\]✗\[\e[0m\] '; fi
  }
  case ";$PROMPT_COMMAND;" in *";_wildstyle_prompt;"*) ;; *) PROMPT_COMMAND="_wildstyle_prompt${PROMPT_COMMAND:+;$PROMPT_COMMAND}";; esac
fi
