# The World in a Day — 6 December 2026

[![Competition](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/sastra-wev/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/sastra-wev/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

A one-page broadsheet that sums up the world's news of Sunday,
6 December 2026 in a single image.

The lead story is the execution of Fort Hood gunman Nidal Hasan —
the first U.S. military execution in 65 years. Below it, panels cover
the expressway tunnel fire that killed 26 in eastern China, Ukraine's
strike on a Russian missile-fuel plant in the Tver region, the attack
on the Reko Diq gold mine camp in Pakistan that killed eight, the new
storm bearing down on Gaza's tent cities, Iran keeping the Strait of
Hormuz closed, and New York's Brooklyn Bridge march for a chef killed
in a subway attack. An "Also Today" strip rounds up the Waltz
appointment, UNESCO's henna listing and the world chess title match.

## How it runs

`main.py` is Python 3.13, standard library only. It copies the
pre-rendered `entry.png` stored beside it into `$MAKEFUN_OUTPUT_DIR`
(or `/output` when the variable is unset), in chunks, and checks the
delivered byte count against the source before reporting success.
The output bytes are the committed PNG, unchanged, on every run.

## Verified artifact

- `entry.png`: 1024 × 1024 PNG, 152,704 bytes (limit 1 MiB)
- sha256: `7ed31c27eaa51d6c1a4eb10e320e5ccda0d59e566846b15526c1603446eb5799`
- Checked in a PIL-free Python venv: two consecutive runs of
  `main.py` produced byte-identical output matching the hash above.
