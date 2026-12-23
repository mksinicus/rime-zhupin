# rime-zhupin | Rime Zhupin Input Scheme

**Version 4.2** · License: MIT

[中文](README.md)

A Rime schema for Mandarin Chinese that splits syllables the way Zhuyin (Bopomofo) does, using a QWERTY keymap inspired by Double Pinyin (Shuangpin). Unlike Double Pinyin, syllables with an _i_, _u_, or _ü_ glide require three keypresses (for example, _zhuang_, _xian_, _lüe_).

## Schemes

| Schema ID | Name | Dictionary | Notes |
|---|---|---|---|
| `zhupin` | 注拼 | `terra_pinyin` | Tone input available (previously `toned_zhupin`) |
| `zhupin_toneless` | 注拼（無聲調） | `luna_pinyin` | Toneless full-spelling variant |

## Features

- **Zhuyin-style syllable structure**: initials, glides, and finals are separated in a phonologically natural way.
- **Multiple preedit formats**: `bopomofo`, `raw`, `pinyin`, and `romatzyh` (`zhupin` only), switchable with a patch.
- **Tone input** (`zhupin`): tones are entered with a final key (`q`, `r`, `z`, `s`, `l`).
- **Based on [terra_pinyin](https://github.com/rime/rime-terra-pinyin)**: uses the `terra_pinyin` dictionary for toned words and phrases, and shares the `terra_pinyin` user dictionary. `zhupin_toneless` uses the `luna_pinyin` dictionary.
- **Position-aware keymap**: a key's role (initial, final, tone, or zero-initial marker) is determined by its position in the syllable.
- **Abbreviations**: initials + tone abbreviations, and initial abbreviations separated with the syllable delimiter `'`.

## Installation

### Dependencies

- `zhupin` requires [terra_pinyin](https://github.com/rime/rime-terra-pinyin)
- `zhupin_toneless` requires [luna_pinyin](https://github.com/rime/rime-luna-pinyin)

Both `terra_pinyin` and `luna_pinyin` ship with most Rime distributions, but their versions may not be up to date.

### Files to install

- `zhupin.schema.yaml`, `zhupin_toneless.schema.yaml` (pick what you need)
- `zhupin_preedit.yaml` (shared preedit rules used by both schemes; without it, the preedit area will not display properly)

### Usage

1. Copy the files above to your Rime user directory and add the schemes to the enabled schema list.
2. Deploy or reload Rime so the new schemas are built.
3. Select `注拼` or `注拼（無聲調）` from the schema list.

## Keymap

![rime-zhupin visual keymap](keymap-en.svg)

### Initials

| Key | Pinyin | Zhuyin |
|---|---|---|
| `v` | _zh_ | ㄓ |
| `i` | _ch_ | ㄔ |
| `u` | _sh_ | ㄕ |

Syllables beginning with _yu_, and the _yo_ in _yong_, are input as `yv`. Other initials are the same as in standard Pinyin.

For Pinyin syllables beginning with _a_, _e_, or _o_, repeat the first letter as the "initial". `eh` is both _ê_ (ㄝ) and zero-initial _eng_ (ㄥ); syllables in ㄥ are rare, so this overlap is accepted, preferring ㄝ.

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
| `i` | _i_ | ㄧ |
| `w` | _u_ | ㄨ |
| `v` | _ü_ | ㄩ |

_er_ or erhua _r_ (ㄦ) syllables are uniformly input as `er`, optionally with a tone, e.g. neutral tone `erl`.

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

### Abbreviations

- **Initial + tone**: omit the final and type only the initial and tone. For example, `uqrsksls` → 生日快乐.
- **Delimiter abbreviation**: separate initials with `'`, e.g. `u'r'k'l'` → 生日快乐.

## Preedit display

Rime inserts a syllable delimiter (usually a space) before applying `preedit_format`. The schema converts each syllable token separately, so the display is correct for multi-syllable candidates as well as single syllables.

The preedit area supports four formats (`zhupin_toneless` does not provide `romatzyh`):

| Format | Description |
|---|---|
| `bopomofo` | Bopomofo |
| `pinyin` | Pinyin |
| `romatzyh` | Gwoyeu Romatzyh |
| `raw` | Raw input code |

The default is `bopomofo`.

Examples:

| Input | Bopomofo | Pinyin | Gwoyeu Romatzyh | Raw input | Hanzi |
|---|---|---|---|---|---|
| `jaq` | ㄐㄧㄚˉ | _jiā_ | _jia_ | jaq | 家 |
| `xvhr` | ㄒㄩㄥˊ | _xióng_ | _shyong_ | xvhr | 熊 |
| `hwgz` | ㄏㄨㄤˇ | _huǎng_ | _hoang_ | hwgz | 谎 |
| `riszil` | ㄖˋ ˙ㄗ | _rì zi_ | _ryh tzy_ | ris zil | 日子 |

- Preedit conversion prioritizes reflecting the input code and giving users more ways to commit text. Therefore, although the current Zhuyin standard does not mark the first tone (ˉ), it still appears in the converted result; likewise, although 不 remains in its basic form *bu* in Gwoyeu Romatzyh, the converted result still follows the actual input code (e.g. `bus` → *buh*).
- `romatzyh` presents untoned characters or neutral-tone characters in their basic form.
- In `zhupin_toneless`, the Pinyin preedit has no tone marks.

Press `C-RET` to commit the preedit text; `C-S-RET` commits the Pinyin of the currently selected candidate.

## Custom patches

### Switching the preedit format

Only `translator/preedit_format` needs to be patched. To use Gwoyeu Romatzyh in `zhupin`, create `zhupin.custom.yaml` in your user directory:

```yaml
patch:
  translator/preedit_format:
    __include: zhupin.schema.yaml:/preedit_formats/romatzyh
```

For `zhupin_toneless`, create `zhupin_toneless.custom.yaml` instead:

```yaml
patch:
  translator/preedit_format:
    __include: zhupin_toneless.schema.yaml:/preedit_formats/pinyin
```

Replace `romatzyh` / `pinyin` with `bopomofo` or `raw` to switch to another format. Delete the patch to return to the default (`bopomofo`). Redeploy after changing it.

### Enabling reverse lookup

Reverse lookup is disabled by default (`reverse_lookup: Null`), while `reverse_lookup_translator` and `reverse_lookup_filter` remain in place. To enable it, refer to the `reverse_lookup` configuration in `terra_pinyin.schema.yaml` and turn it on with a patch. For example, add this to `zhupin.custom.yaml`:

```yaml
patch:
  reverse_lookup:
    __include: terra_pinyin.schema.yaml:/reverse_lookup
  "recognizer/patterns/reverse_lookup": "`[a-z]*'?$"
```

This enables stroke-order reverse lookup with `` ` `` (`terra_pinyin` uses the `stroke` dictionary). For another reverse-lookup dictionary, copy its corresponding `reverse_lookup` block and `recognizer/patterns/reverse_lookup`.

### Other common patch examples

```yaml
# Rime schema
# encoding: utf-8

patch:
  "translator/dictionary": terra_pinyin.extended
  "switches/@2/reset": 1
  menu/page_size: 5
```

- `translator/dictionary`: use the custom `terra_pinyin.extended` dictionary.
- `switches/@2/reset`: default the third switch (`simplification`) to Simplified Chinese.
- `menu/page_size`: show 5 candidates per page.

## License

Licensed under the MIT License. See [LICENSE](LICENSE).

## Credits

This schema is heavily inspired by zaqzrh's [Tone-double_pinyin](https://github.com/zaqzrh/Tone-double_pinyin/) schema.

The initial + tone abbreviation input method in `zhupin` was inspired by [double-bopomo](https://github.com/imper0502/rime-double-bopomo/), but its implementation was not referenced.
