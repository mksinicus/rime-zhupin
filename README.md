# rime-zhupin | Rime 注拼输入方案

**版本 4.2** · 许可：MIT

[English](README.en.md)

以注音（ㄅㄆㄇㄈ）的方式切分音节、基于汉语拼音并适用于 QWERTY 键盘的 Rime 汉语普通话输入方案。键位受到双拼启发，但与双拼不同：包含 *i*、*u*、*ü* 介音的音节需要三次击键（如 *zhuang*、*xian*、*lüe*）。

## 方案

| Schema ID | 名称 | 词库 | 说明 |
|---|---|---|---|
| `zhupin` | 注拼 | `terra_pinyin` | 可输入声调（旧版为 `toned_zhupin`） |
| `zhupin_toneless` | 注拼（無聲調） | `luna_pinyin` | 使用无声调词库的全拼版 |

## 特点

- **注音式音节结构**：按音系自然的方式区分声母、介音和韵母。
- **多种预编辑区显示**：`bopomofo`、`raw`、`pinyin`、`romatzyh`（仅 `zhupin`）四种格式，可用 patch 切换。
- **带调输入**（`zhupin`）：用 `q`、`r`、`z`、`s`、`l` 输入声调。
- **基于 [terra_pinyin](https://github.com/rime/rime-terra-pinyin)**：使用 `terra_pinyin` 词库提供的带调词条，与 `terra_pinyin` 共用用户词库。`zhupin_toneless` 使用 `luna_pinyin` 的词库。
- **位置决定键位角色**：同一字母在音节中的位置决定它是声母、韵母、声调还是零声母占位符。
- **简拼**：支持声母 + 声调简拼，以及用分词键 `'` 分隔的声母简拼。

## 安装

### 依赖

- `zhupin` 需要 [terra_pinyin](https://github.com/rime/rime-terra-pinyin)
- `zhupin_toneless` 需要 [luna_pinyin](https://github.com/rime/rime-luna-pinyin)

`terra_pinyin` 和 `luna_pinyin` 在大多数 Rime 发行版中都附带，但版本可能不是最新。

### 安装文件

- `zhupin.schema.yaml`、`zhupin_toneless.schema.yaml`（按需要选择）
- `zhupin_preedit.yaml`（两套方案共用的 preedit 规则；缺少它时预编辑区无法正常显示）

### 用法

1. 将上述文件复制到 Rime 用户目录，并加入启用的方案清单。
2. 重新部署或重载 Rime，使方案生效。
3. 在方案选单中选择 `注拼` 或 `注拼（無聲調）`。

## 键位

![rime-zhupin 注拼键位图](keymap.svg)

### 声母

| 键 | 拼音 | 注音 |
|---|---|---|
| `v` | _zh_ | ㄓ |
| `i` | _ch_ | ㄔ |
| `u` | _sh_ | ㄕ |

拼音以 _yu_ 开头的音节，以及 _yong_ 中的 _yo_，输入为 `yv`。其余声母与标准拼音相同。

像许多双拼方案一样，零声母音节需要重复韵母的首字母。`eh` 同时表示 _ê_（ㄝ）和零声母 _eng_（ㄥ）；ㄥ 的字很少，所以接受这个重合，优先为 ㄝ。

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
| `i` | _i_ | ㄧ |
| `w` | _u_ | ㄨ |
| `v` | _ü_ | ㄩ |

*er* 或儿化音 *r*（ㄦ）音节统一输入 `er`，可以带调，如轻声 `erl`。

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

### 简拼

- **声母 + 声调**：省略韵母，只输入声母和声调。例如 `uqrsksls` → 生日快乐。
- **分词键简拼**：用 `'` 分隔声母，例如 `u'r'k'l'` → 生日快乐。

## 预编辑区显示

Rime 会在应用 `preedit_format` 前插入音节分隔符（通常是空格）。本方案按音节逐个转换，因此单音节和多音节候选都能正确显示。

预编辑区支持以下四种格式（`zhupin_toneless` 不提供 `romatzyh`）：

| 格式 | 名称 |
|---|---|
| `bopomofo` | 注音符号 |
| `pinyin` | 拼音 |
| `romatzyh` | 国语罗马字 |
| `raw` | 输入码原文 |

默认格式为 `bopomofo`。

示例：

| 输入 | 注音 | 拼音 | 国语罗马字 | 输入码 | 汉字 |
|---|---|---|---|---|---|
| `jaq` | ㄐㄧㄚˉ | _jiā_ | _jia_ | jaq | 家 |
| `xvhr` | ㄒㄩㄥˊ | _xióng_ | _shyong_ | xvhr | 熊 |
| `hwgz` | ㄏㄨㄤˇ | _huǎng_ | _hoang_ | hwgz | 谎 |
| `riszil` | ㄖˋ ˙ㄗ | _rì zi_ | _ryh tzy_ | ris zil | 日子 |

- 预编辑区转换重视反映输入码和为用家提供更多上屏的可能性。因此，尽管现行注音符号标准不标阴平（ˉ），转换结果中仍会呈现；同理，尽管国语罗马字中“不”字保持基本形式 *bu*，转换结果仍按实际输入码呈现（如 `bus` → *buh*）。
- `romatzyh` 格式把未标调字或轻声字的字音呈现为基本形式。
- `zhupin_toneless` 的拼音不标声调。

使用 `C-RET` 可将预编辑区内容上屏；使用 `C-S-RET` 可将当前选择的词语拼音上屏。

## 自定义 patch

### 切换 preedit 显示格式

只需 patch `translator/preedit_format`。以 `zhupin` 切换为国语罗马字为例，在用户目录建立 `zhupin.custom.yaml`：

```yaml
patch:
  translator/preedit_format:
    __include: zhupin.schema.yaml:/preedit_formats/romatzyh
```

`zhupin_toneless` 对应创建 `zhupin_toneless.custom.yaml`，改为：

```yaml
patch:
  translator/preedit_format:
    __include: zhupin_toneless.schema.yaml:/preedit_formats/pinyin
```

把 `romatzyh` / `pinyin` 换成 `bopomofo`、`raw` 即可切换其他格式；要恢复默认，删除该 patch 即可（默认 `bopomofo`）。切换后需重新部署。

### 开启反查

方案默认关闭反查（`reverse_lookup: Null`），但保留了 `reverse_lookup_translator` 与 `reverse_lookup_filter`。需要反查时，可以参考 `terra_pinyin.schema.yaml` 的 `reverse_lookup` 配置，用 patch 开启。例如在 `zhupin.custom.yaml` 中加入：

```yaml
patch:
  reverse_lookup:
    __include: terra_pinyin.schema.yaml:/reverse_lookup
  "recognizer/patterns/reverse_lookup": "`[a-z]*'?$"
```

这样按 `` ` `` 即可按其笔画码反查（`terra_pinyin` 使用的是 `stroke` 词库）。若要换成其他反查词库，复制对应的 `reverse_lookup` 配置和 `recognizer/patterns/reverse_lookup` 即可。

### 其他常用patch举例

```yaml
# Rime schema
# encoding: utf-8

patch:
  "translator/dictionary": terra_pinyin.extended
  "switches/@2/reset": 1
  menu/page_size: 5
```

说明：

- `translator/dictionary`: 使用自建的 `terra_pinyin.extended` 扩展词库。
- `switches/@2/reset`: 第 3 个开关（简繁体 `simplification`）默认切到简体。
- `menu/page_size`: 候选每页 5 个字。

## 许可

本项目采用 MIT License，详见 [LICENSE](LICENSE)。

## 致谢

本方案的实现方式受 zaqzrh 的[带调双拼](https://github.com/zaqzrh/Tone-double_pinyin/)启发。

`zhupin` 的声母+声调简拼输入受到 [雙碼注音](https://github.com/imper0502/rime-double-bopomo/) 的启发，但并未参考其实现方式。
