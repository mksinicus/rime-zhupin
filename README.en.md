# rime-zhupin | Rime Zhupin Input Scheme

**Version 4.0** · Schema ID: `toned_zhupin` · License: MIT

[中文](README.md)

A Rime schema for Mandarin Chinese that splits syllables the way Zhuyin (Bopomofo) does, using a QWERTY keymap inspired by Double Pinyin (Shuangpin). Unlike Double Pinyin, syllables with an _i_, _u_, or _ü_ glide require three keypresses (for example, _zhuang_, _xian_, _lüe_).

## Features

- **Zhuyin-style syllable structure**: initials, glides, and finals are separated in a phonologically natural way.
- **Bopomofo preedit display**: the preedit area shows Bopomofo symbols while you type, including multi-syllable input.
- **Tone input**: tones are entered with a final key (`q`, `z`, `r`, `s`, `l`).
- **Based on [terra_pinyin](https://github.com/rime/rime-terra-pinyin)**: uses the `terra_pinyin` dictionary for toned words and phrases, and shares the `terra_pinyin` user dictionary.
- **Position-aware keymap**: a key's role (initial, final, tone, or zero-initial marker) is determined by its position in the syllable.

## Installation

### Dependencies

- [terra_pinyin](https://github.com/rime/rime-terra-pinyin)

### Usage

1. Copy `toned_zhupin.schema.yaml` to your Rime user directory.
2. Deploy or reload Rime so the new schema is built.
3. If the `dictionary: terra_pinyin.extended` line is not suitable for your setup, change it to `terra_pinyin` as noted in the schema comments.

## Keymap

![rime-zhupin visual keymap](keymap-en.svg)

### Initials

| Key | Pinyin | Zhuyin |
|---|---|---|
| `v` | _zh_ | ㄓ |
| `i` | _ch_ | ㄔ |
| `u` | _sh_ | ㄕ |

Syllables beginning with _yu_, and the _yo_ in _yong_, are input as `yv`. Other initials are the same as in standard Pinyin.

For Pinyin syllables beginning with _a_, _e_, or _o_, repeat the first letter as the "initial". `eh` is both `ê` (ㄝ) and zero-initial `eng` (ㄥ); syllables in ㄥ are rare, so this overlap is accepted, preferring ㄝ.

### Finals

| Key | Pinyin | Zhuyin |
|---|---|---|
| `a` | _a_ | ㄚ |
| `o` | _o_ | ㄛ |
| `e` | _e_ | ㄜ |
| `eh` | _ê_ | ㄝ |
| `x` | _ai_ | ㄞ |
| `c` | _ei_ | ㄟ |
| `d` | _ao_ | ㄠ |
| `f` | _ou_ | ㄡ |
| `b` | _an_ | ㄢ |
| `n` | _en_ | ㄣ |
| `g` | _ang_ | ㄤ |
| `h` | _eng_ | ㄥ |
| `er` | _er_ | ㄦ |
| `r` | _r_ | ㄦ |
| `i` | _i_ | ㄧ |
| `w` | _u_ | ㄨ |
| `v` | _ü_ | ㄩ |

### Glide combinations

| Input | Pinyin | Zhuyin |
|---|---|---|
| `ia` | _ia_ | ㄧㄚ |
| `ie` | _ie_ | ㄧㄝ |
| `id` | _iao_ | ㄧㄠ |
| `if` | _iu_ | ㄧㄡ |
| `ib` | _ian_ | ㄧㄢ |
| `in` | _in_ | ㄧㄣ |
| `ig` | _iang_ | ㄧㄤ |
| `ih` | _ing_ | ㄧㄥ |
| `wa` | _ua_ | ㄨㄚ |
| `wo` | _uo_ | ㄨㄛ |
| `wx` | _uai_ | ㄨㄞ |
| `wc` | _ui_ | ㄨㄟ |
| `wb` | _uan_ | ㄨㄢ |
| `wn` | _un_ | ㄨㄣ |
| `wg` | _uang_ | ㄨㄤ |
| `wh` | _ong_ | ㄨㄥ |
| `ve` | _üe_ | ㄩㄝ |
| `vb` | _üan_ | ㄩㄢ |
| `vn` | _ün_ | ㄩㄣ |
| `vh` | _iong_ | ㄩㄥ |
| `yvh` | _yong_ | ㄩㄥ |

### Implicit i glide after j/q/x

| Input | Pinyin | Zhuyin |
|---|---|---|
| `ja` | _jia_ | ㄐㄧㄚ |
| `qb` | _qian_ | ㄑㄧㄢ |
| `xh` | _xing_ | ㄒㄧㄥ |

The _ü_ glide is input as usual, e.g. `jve` _jue_ ㄐㄩㄝ.

### Tones

| Key | Tone | Zhuyin example |
|---|---|---|
| `q` | 1 (ˉ) | ㄇㄚˉ |
| `r` | 2 (ˊ) | ㄇㄚˊ |
| `z` | 3 (ˇ) | ㄇㄚˇ |
| `s` | 4 (ˋ) | ㄇㄚˋ |
| `l` | 5 / neutral (˙) | ˙ㄇㄚ |

## Preedit display

Rime inserts a syllable delimiter (usually a space) before applying `preedit_format`. The schema converts each syllable token separately, so Bopomofo is displayed correctly for multi-syllable candidates as well as single syllables.

- `jaq` → ㄐㄧㄚˉ (_jiā_ 家)
- `xvhr` → ㄒㄩㄥˊ (_xióng_ 熊)
- `hwgz` → ㄏㄨㄤˇ (_huǎng_ 谎)
- `riszil` → ㄖˋ ˙ㄗ (_rì zi_ 日子)

Press `C-RET` to commit the preedit text (Bopomofo); `C-S-RET` commits Pinyin.

## License

Licensed under the MIT License. See [LICENSE](LICENSE).

## Credits

This schema is heavily inspired by zaqzrh's [Tone-double_pinyin](https://github.com/zaqzrh/Tone-double_pinyin/) schema. I would like to fork it, but since it does not provide a license, I didn't risk doing so.
