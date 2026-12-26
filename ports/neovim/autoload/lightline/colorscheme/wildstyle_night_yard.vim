" Wildstyle Night Yard for Neovim (lightline). Copyright (c) 2026 HexRelic. MIT License. https://github.com/HexRelic/wildstyle
let s:p = {}
let s:p.normal = { 'left': [['#080b1a', '#c6ff3d', 0, 2], ['#f2f5ff', '#141b3f', 15, 0]], 'middle': [['#8892c4', '#0f1533', 12, 0]], 'right': [['#080b1a', '#c6ff3d', 0, 2], ['#f2f5ff', '#141b3f', 15, 0]] }
let s:p.insert = { 'left': [['#080b1a', '#c6ff3d', 0, 2], ['#f2f5ff', '#141b3f', 15, 0]], 'middle': [['#8892c4', '#0f1533', 12, 0]], 'right': [['#080b1a', '#c6ff3d', 0, 2], ['#f2f5ff', '#141b3f', 15, 0]] }
let s:p.visual = { 'left': [['#080b1a', '#a45cff', 0, 5], ['#f2f5ff', '#141b3f', 15, 0]], 'middle': [['#8892c4', '#0f1533', 12, 0]], 'right': [['#080b1a', '#a45cff', 0, 5], ['#f2f5ff', '#141b3f', 15, 0]] }
let s:p.replace = { 'left': [['#080b1a', '#ff3d9e', 0, 1], ['#f2f5ff', '#141b3f', 15, 0]], 'middle': [['#8892c4', '#0f1533', 12, 0]], 'right': [['#080b1a', '#ff3d9e', 0, 1], ['#f2f5ff', '#141b3f', 15, 0]] }
let s:p.command = { 'left': [['#080b1a', '#ffd84d', 0, 3], ['#f2f5ff', '#141b3f', 15, 0]], 'middle': [['#8892c4', '#0f1533', 12, 0]], 'right': [['#080b1a', '#ffd84d', 0, 3], ['#f2f5ff', '#141b3f', 15, 0]] }
let s:p.terminal = { 'left': [['#080b1a', '#22e6f2', 0, 6], ['#f2f5ff', '#141b3f', 15, 0]], 'middle': [['#8892c4', '#0f1533', 12, 0]], 'right': [['#080b1a', '#22e6f2', 0, 6], ['#f2f5ff', '#141b3f', 15, 0]] }
let s:p.inactive = { 'left': [['#8892c4', '#0f1533', 12, 0]], 'middle': [['#8892c4', '#0f1533', 12, 0]], 'right': [['#8892c4', '#0f1533', 12, 0]] }
let s:p.tabline = { 'left': [['#8892c4', '#141b3f', 12, 0]], 'tabsel': [['#080b1a', '#c6ff3d', 0, 2]], 'middle': [['#8892c4', '#0f1533', 12, 0]], 'right': [['#f2f5ff', '#141b3f', 15, 0]] }
let s:p.normal.error = [['#080b1a', '#ff3d9e', 0, 1]]
let s:p.normal.warning = [['#080b1a', '#ffd84d', 0, 3]]
let g:lightline#colorscheme#wildstyle_night_yard#palette = lightline#colorscheme#flatten(s:p)
