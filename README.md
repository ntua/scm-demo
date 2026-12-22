# simpleIO

A small library for reading and writing text files.

> **About this repository.** simpleIO is the running example of the lecture on software configuration
> management (SCM) of the Software Engineering course at NTUA. Its history was made for the lecture: the
> developers Alice and Bob and all dates are fixed, so the commit IDs here are the ones on the slides.
> The change requests and pull request #23 were recreated on GitHub with the numbers that the slides use.

## Asynchronous reading

`await read_lines_async(path)` reads a file without blocking.

## Changes in 2.0

`read_all` was removed; use `open(path).read()`.

## Where to find the lecture's examples

Slide numbers refer to the lecture deck (version 2); slides 36–45 are its appendix with the git commands.

| Slides | SCM concept | Where to look in this repository |
|---|---|---|
| 21–22, 36–37 | Configuration items, revisions (commits) | `.gitignore`; commits 143a7a2, b098913 |
| 23–24, 38 | Branches as codelines and variants | Branches `main`, `maint/1.2`, `feature/async-read`; Insights → Network |
| 25–26, 42 | Merging, concurrent changes, conflicts | 9cdd756: `main` merged into the branch of #21, with a conflict with #22 |
| 27, 39 | Baselines (releases) | Tags and releases v1.0 … v2.0.1 |
| 28, 40 | Fixing a released version | Issue #12 → d8dabcd on `maint/1.2` (v1.2.1) → fee3600 on `main` (`cherry-pick -x`) |
| 29, 41–43 | Change control | Issue #21 → pull request #23 → merge commit b7ba573, which closes #21 |
| 31, 44 | Status reporting, traceability | Closed issues with their linked commits, e.g. #12, #15, #18 |
| 32, 45 | Finding the change that broke a baseline | Issue #24 → first bad commit f64ba4f (#16) → fix fbbdfba (v2.0.1) |

### Try it yourself

```sh
git clone https://github.com/ntua/scm-demo.git
cd scm-demo
git log --graph --oneline --all          # the history of slide 24
git tag -n                               # the baselines
git log --all --oneline --grep='#12'     # the commits of change request #12
git bisect start v2.0 v1.3               # slide 32; needs Python 3.9+ and pytest
git bisect run python3 -m pytest -q tests
git bisect reset
```

`main` is protected: changes reach it through pull requests.
