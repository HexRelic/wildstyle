" Wildstyle Chrome Wall for Neovim (lightline). Copyright (c) 2026 HexRelic. MIT License. https://github.com/HexRelic/wildstyle
let s:p = {}
let s:p.normal = { 'left': [['#f7f9ff', '#446900', 11, 2], ['#14183a', '#e1e7f8', 0, 14]], 'middle': [['#464f80', '#e9edfb', 7, 14]], 'right': [['#f7f9ff', '#446900', 11, 2], ['#14183a', '#e1e7f8', 0, 14]] }
let s:p.insert = { 'left': [['#f7f9ff', '#446900', 11, 2], ['#14183a', '#e1e7f8', 0, 14]], 'middle': [['#464f80', '#e9edfb', 7, 14]], 'right': [['#f7f9ff', '#446900', 11, 2], ['#14183a', '#e1e7f8', 0, 14]] }
let s:p.visual = { 'left': [['#f7f9ff', '#6b2ecf', 11, 5], ['#14183a', '#e1e7f8', 0, 14]], 'middle': [['#464f80', '#e9edfb', 7, 14]], 'right': [['#f7f9ff', '#6b2ecf', 11, 5], ['#14183a', '#e1e7f8', 0, 14]] }
let s:p.replace = { 'left': [['#f7f9ff', '#b3005e', 11, 1], ['#14183a', '#e1e7f8', 0, 14]], 'middle': [['#464f80', '#e9edfb', 7, 14]], 'right': [['#f7f9ff', '#b3005e', 11, 1], ['#14183a', '#e1e7f8', 0, 14]] }
let s:p.command = { 'left': [['#f7f9ff', '#7e5a00', 11, 3], ['#14183a', '#e1e7f8', 0, 14]], 'middle': [['#464f80', '#e9edfb', 7, 14]], 'right': [['#f7f9ff', '#7e5a00', 11, 3], ['#14183a', '#e1e7f8', 0, 14]] }
let s:p.terminal = { 'left': [['#f7f9ff', '#08657b', 11, 6], ['#14183a', '#e1e7f8', 0, 14]], 'middle': [['#464f80', '#e9edfb', 7, 14]], 'right': [['#f7f9ff', '#08657b', 11, 6], ['#14183a', '#e1e7f8', 0, 14]] }
let s:p.inactive = { 'left': [['#464f80', '#e9edfb', 7, 14]], 'middle': [['#464f80', '#e9edfb', 7, 14]], 'right': [['#464f80', '#e9edfb', 7, 14]] }
let s:p.tabline = { 'left': [['#464f80', '#e1e7f8', 7, 14]], 'tabsel': [['#f7f9ff', '#446900', 11, 2]], 'middle': [['#464f80', '#e9edfb', 7, 14]], 'right': [['#14183a', '#e1e7f8', 0, 14]] }
let s:p.normal.error = [['#f7f9ff', '#b3005e', 11, 1]]
let s:p.normal.warning = [['#f7f9ff', '#7e5a00', 11, 3]]
let g:lightline#colorscheme#wildstyle_chrome_wall#palette = lightline#colorscheme#flatten(s:p)
