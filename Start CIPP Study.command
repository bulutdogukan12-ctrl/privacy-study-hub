#!/bin/zsh
cd "${0:A:h}"
export PATH="/Users/dogu/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin:$PATH"
if [[ ! -d node_modules ]]; then
  print 'Install dependencies first: pnpm install'
  read
  exit 1
fi
open 'http://127.0.0.1:5186'
node node_modules/vite/bin/vite.js --host 127.0.0.1 --port 5186 --strictPort
