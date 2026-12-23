#!/usr/bin/env nu
#
# 打包发布压缩包。
# 用法：nu build.nu

const DIST_DIR = "dist"
const TERRA_DICT = 'ref/terra_pinyin.dict.yaml'

const RELEASE_FILES = [
  zhupin.schema.yaml
  zhupin_preedit.yaml
  zhupin_toneless.schema.yaml
  LICENSE
  README.md
  README.en.md
  keymap.svg
  keymap-en.svg
]

def release-filename []: nothing -> string {
  let version = open zhupin.schema.yaml | get schema.version
  $"rime-zhupin-v($version).tar.gz"
}

export def package-release [] {
  mkdir $DIST_DIR
  ^tar caf ($DIST_DIR | path join (release-filename)) ...$RELEASE_FILES
}

export def benchmark [] {
  ^uv run scripts/benchmark.py --dict $TERRA_DICT
}

export def main [] {
  package-release
}
