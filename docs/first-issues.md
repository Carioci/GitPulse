# First issues (copy each one into GitHub Issues)

1. **Add `--version` option.** Done when `python -m gitpulse --version` prints the version.
2. **Show a count per severity.** Done when the summary lists high, medium and low.
3. **Add `--exclude` option.** Done when chosen folders are skipped, with a test.
4. **Detect large files.** New analyzer flagging `.py` files over 500 lines, with a test.
5. **Detect TODO/FIXME comments.** New analyzer, severity low, with a test.
6. **Check `package.json`.** Flag versions set to `*` or `latest`, with a test.
7. **Vulnerability check.** Run `pip-audit` and report results as `high` findings.
8. **Markdown report.** Add `--markdown FILE`.
