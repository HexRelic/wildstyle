# Wildstyle Chrome Wall for Oh My Zsh. Copyright (c) 2026 HexRelic. MIT License. https://github.com/HexRelic/wildstyle
setopt prompt_subst
_wildstyle_git() { local _wildstyle_b=$(git_current_branch 2>/dev/null); _wildstyle_b=${_wildstyle_b//\%/%%}; [[ -n $_wildstyle_b ]] && print -rn -- "%K{#b3005e}%F{#ffffff}%B $_wildstyle_b %b%f%k" }
PROMPT=$'%K{#446900}%F{#ffffff}%B ✶ %~ %b%f%k$(_wildstyle_git)
%(?.%F{#b3005e}%B➤%b%f.%F{#b3005e}%B✗%b%f) '
RPROMPT=$'%(?..%K{#ffffff}%F{#0b1026}%B buffed, %? %b%f%k)'
