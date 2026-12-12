# The circled-number ranges, measured — and the guard that was wrong

**Why this file exists.** This seat typed `㉾` and `㉿` for ㊾ and ㊿ twice, at `r7985` and
again at `r7987`, and both times they were Korean symbols. At `r7987+cc66.3` a guard was added to
catch it — and **that guard was over-broad in a way that would have blocked legitimate glyphs.**
The ranges below are read from `unicodedata` rather than remembered.

## The circled numbers, by name

| codepoints | glyphs | Unicode name |
|---|---|---|
| `U+2460`–`U+2473` | ① … ⑳ | `CIRCLED DIGIT ONE` … `CIRCLED NUMBER TWENTY` |
| `U+3251`–`U+325F` | ㉑ … ㉟ | `CIRCLED NUMBER TWENTY ONE` … `CIRCLED NUMBER THIRTY FIVE` |
| `U+32B1`–`U+32BF` | ㊱ … ㊿ | `CIRCLED NUMBER THIRTY SIX` … `CIRCLED NUMBER FIFTY` |

**There is no circled 51**, which is why `69` writes item `(51)` in parentheses rather than as a
glyph.

## The block that must be banned — and the one that must NOT be

`U+3260`–`U+327F` is Korean: `CIRCLED HANGUL KIYEOK` through `CIRCLED HANGUL IEUNG U` and then
`KOREAN STANDARD SYMBOL`. The three this seat kept typing live there:

| typed | is actually |
|---|---|
| `U+327C` | `CIRCLED KOREAN CHARACTER CHAMKO` (wanted ㊼ `U+32BC`) |
| `U+327E` | `CIRCLED HANGUL IEUNG U` (wanted ㊾ `U+32BE`) |
| `U+327F` | `KOREAN STANDARD SYMBOL` (wanted ㊿ `U+32BF`) |

⛔ **The guard written at `r7987+cc66.3` banned `U+3200`–`U+32AF`.** That range **contains
`U+3251`–`U+325F`**, the circled numbers twenty-one to thirty-five — which `FOR_66.md`'s earlier
sections use **116 times**. So the guard would reject a legitimate ㉞, and a seat copying it would
"repair" valid glyphs. It passed on `RESULT.md` only because that file happens not to use 21–35.

⇒ **The correct guard is `0x3260 <= ord(c) <= 0x327F`**, and the right habit is not a range check at
all: build the glyph with `unicodedata.lookup('CIRCLED NUMBER FIFTY')` and never type the escape.
The range check is a backstop for text that arrives already written.

```python
import unicodedata as U
FIFTY = U.lookup('CIRCLED NUMBER FIFTY')          # correct by construction
assert not any(0x3260 <= ord(c) <= 0x327F for c in text)   # backstop, not the method
```
