# Wildstyle Night Yard for Oh My Zsh. Copyright (c) 2026 HexRelic. MIT License. https://github.com/HexRelic/wildstyle
setopt prompt_subst
_wildstyle_git() { local _wildstyle_b=$(git_current_branch 2>/dev/null); _wildstyle_b=${_wildstyle_b//\%/%%}; [[ -n $_wildstyle_b ]] && print -rn -- "%K{#ff3d9e}%F{#05070f}%B $_wildstyle_b %b%f%k" }
PROMPT=$'%K{#c6ff3d}%F{#05070f}%B ✶ %~ %b%f%k$(_wildstyle_git)
%(?.%F{#ff3d9e}%B➤%b%f.%F{#ff3d9e}%B✗%b%f) '
RPROMPT=$'%(?..%K{#f8faff}%F{#05070f}%B buffed, %? %b%f%k)'
