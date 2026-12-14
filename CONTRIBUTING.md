# Contributing to India Flood AI

Thank you for helping! Every kind of contribution is welcome: bug reports, ideas, better
translations, new data sources and code.

## Easy ways to help
- **Report a flood the AI missed, or a false alarm.** Open an issue with the district, the
  dates and a link to a news or official report.
- **Check a translation.** The flood alerts in `ai/alerts.py` are drafts in 12 Indian languages.
  If you read one of them natively, please correct it.
- **Report a website problem.** Open an issue saying what you did, what happened, and which
  browser and device you used.

## Working on the code
- **The website** is plain HTML and JavaScript in `site/index.html`, with no build step. Open it
  through any small local web server to try changes.
- **The AI** is Python in `ai/`. See [ai/README.md](ai/README.md) to set it up, run the checks
  (`pytest -q`) and update the website's data.
- Open a pull request describing what you changed and why.

## Ground rules
- **Be honest about results.** Change models or features only when they help on the tuning
  years (2016-2021), and report the 2022-2023 test numbers as they are, good or bad.
- **Keep the inputs identical** for training and live prediction. Both use `ai/src/features.py`.
- **Use only free data that needs no account.** Add any new source to `DATA_LICENSES.md`.
- **Keep it readable for beginners,** with plain-English comments.
- **Be kind.** Everyone is welcome here.
