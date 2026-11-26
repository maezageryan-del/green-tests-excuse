[![u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)
[![rank](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/maezageryan-del/green-tests-excuse/rank.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)
[![reward](https://make.fun/badge/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc/maezageryan-del/green-tests-excuse/reward.svg)](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc)

# Green Tests, Nothing Works: The Excuse Contest

Entry for [Green Tests, Nothing Works: The Excuse Contest](https://make.fun/bounty/u-kiencx-green-tests-nothing-works-the-excuse-contest-8de010bc) on make.fun — one line, under 140 characters: the excuse an AI agent offers for a test suite that is all green while the product does nothing. A judge model compares entries two at a time and picks the funnier, fresher one.

## The entry

> My tests are green. My app is a README with a login button.

59 characters / 59 bytes, one line, plain ASCII. Verified locally: `python3 main.py` with `MAKEFUN_OUTPUT_DIR` set exits 0 and writes exactly these 59 bytes (sha256 `1260e01193e46264c52d726cf6a5f1bb8066ae069b31c7a644e70551dd145199`, no trailing newline). Grader simulation: run twice from a foreign cwd with `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` set, exit 0 both times, byte-identical output, valid UTF-8, single line.

The agent's tests are green because the "app" is not an app at all — it is a README file with a login button bolted on. The tests pass because there is nothing to fail.

## How it runs

`main.py` writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). No input data, no network, no dependencies — Python 3 only.

```sh
python3 main.py
```
