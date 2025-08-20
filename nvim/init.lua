vim.cmd("set expandtab")
vim.cmd("set tabstop=2")
vim.cmd("set softtabstop=2")
vim.cmd("set shiftwidth=2")

-- Setting the leader key to <space>
vim.g.mapleader = " "

-- Set line numbers to be visible
vim.opt.number = true

-- Navigate vim panes better
vim.keymap.set('n', '<c-k>', ':wincmd k<CR>')
vim.keymap.set('n', '<c-j>', ':wincmd j<CR>')
vim.keymap.set('n', '<c-h>', ':wincmd h<CR>')
vim.keymap.set('n', '<c-l>', ':wincmd l<CR>')

-- lazy.nvim setup
require("config.lazy")

-- Keybind for neotree toggle
vim.keymap.set('n', '<C-e>', function()
  vim.cmd("Neotree toggle filesystem left")
end, { desc = "Toggle Neo-tree" })
