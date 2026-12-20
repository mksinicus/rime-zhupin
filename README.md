# rime-zhupin | Rime 注拼输入方案

**版本 4.0** · Schema ID: `toned_zhupin` · 许可：MIT

[English](README.en.md)

以注音（ㄅㄆㄇㄈ）的方式切分音节、基于汉语拼音并适用于 QWERTY 键盘的 Rime 汉语普通话输入方案。键位受到双拼启发，但与双拼不同：包含 *i*、*u*、*ü* 介音的音节需要三次击键（如 *zhuang*、*xian*、*lüe*）。

## 特点

- **注音式音节结构**：按音系自然的方式区分声母、介音和韵母。
- **预编辑区显示注音**：输入时实时显示注音符号，并支持多音节转换。
- **带调输入**：用 `q`、`z`、`r`、`s`、`l` 输入声调。
- **基于 [terra_pinyin](https://github.com/rime/rime-terra-pinyin)**：使用 `terra_pinyin` 词库提供的带调词条，与 `terra_pinyin` 共用用户词库。
- **位置决定键位角色**：同一字母在音节中的位置决定它是声母、韵母、声调还是零声母占位符。

## 安装

### 依赖

- [terra_pinyin](https://github.com/rime/rime-terra-pinyin)

### 用法

1. 将 `toned_zhupin.schema.yaml` 复制到 Rime 用户目录。
2. 重新部署或重载 Rime，使方案生效。
3. 如果 `dictionary: terra_pinyin.extended` 不适合你的环境，可按 schema 文件中的注释改为 `terra_pinyin`。

## 键位

![rime-zhupin 注拼键位图](keymap.svg)

### 声母

| 键 | 拼音 | 注音 |
|---|---|---|
| `v` | _zh_ | ㄓ |
| `i` | _ch_ | ㄔ |
| `u` | _sh_ | ㄕ |

拼音以 _yu_ 开头的音节，以及 _yong_ 中的 _yo_，输入为 `yv`。其余声母与标准拼音相同。

像许多双拼方案一样，零声母音节需要重复韵母的首字母。`eh` 同时表示 `ê`（ㄝ）和零声母 `eng`（ㄥ）；ㄥ 的字很少，所以接受这个重合，优先为 ㄝ。

### 韵母

| 键 | 拼音 | 注音 |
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

### 介音组合

| 输入 | 拼音 | 注音 |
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

### j/q/x 默认带 i 介音

| 输入 | 拼音 | 注音 |
|---|---|---|
| `ja` | _jia_ | ㄐㄧㄚ |
| `qb` | _qian_ | ㄑㄧㄢ |
| `xh` | _xing_ | ㄒㄧㄥ |

*ü* 介音正常输入，如 `jve` *jue* ㄐㄩㄝ。

### 声调

| 键 | 声调 | 注音示例 |
|---|---|---|
| `q` | 1 (ˉ) | ㄇㄚˉ |
| `r` | 2 (ˊ) | ㄇㄚˊ |
| `z` | 3 (ˇ) | ㄇㄚˇ |
| `s` | 4 (ˋ) | ㄇㄚˋ |
| `l` | 5 / 轻声 (˙) | ˙ㄇㄚ |

## 预编辑区显示

Rime 会在应用 `preedit_format` 前插入音节分隔符（通常是空格）。本方案按音节逐个转换，因此单音节和多音节候选都能正确显示注音符号。

- `jaq` → ㄐㄧㄚˉ（_jiā_ 家）
- `xvhr` → ㄒㄩㄥˊ（_xióng_ 熊）
- `hwgz` → ㄏㄨㄤˇ（_huǎng_ 谎）
- `riszil` → ㄖˋ ˙ㄗ（_rì zi_ 日子）

使用 `C-RET` 可将预编辑区内容（注音）上屏；使用 `C-S-RET` 可将拼音上屏。

## 许可

本项目采用 MIT License，详见 [LICENSE](LICENSE)。

## 致谢

本方案的实现方式受 zaqzrh 的[带调双拼](https://github.com/zaqzrh/Tone-double_pinyin/)启发。原作者没有注明许可证，所以我没有 fork 而是新开了仓库。
