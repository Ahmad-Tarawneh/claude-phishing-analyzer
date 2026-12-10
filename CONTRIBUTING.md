# Contributing

Thanks for helping! Real-world testers are what make this skill good.

## Easy ways to help
- **Report a false positive or a miss.** Open an issue describing it. Please don't upload real emails containing other people's data; anonymise them or describe the pattern instead.
- **Add a phishing brand**: a one-line PR. Add `"keyword": ("realdomain.com",)` to `BRANDS` in `analyze_email.py`, plus a look-alike case in `tests/test_phishing.py`.

## Adding or changing a check
1. Change the engine in `skills/phishing-email-analyzer/scripts/`, with a new unique ID for a new check.
2. Document it in `skills/phishing-email-analyzer/references/`.
3. Add a test that shows it firing on a bad case **and not firing** on a legitimate one. False alarms cost trust faster than misses.
4. Run `python3 -m pytest -q`.

## Ground rules
- Python standard library only, so users never need `pip install`. Python 3.10+.
- Test data is generated, not hand-edited: `python3 tools/make_email_fixtures.py`.
- After changing the skill, rebuild the package: `python3 tools/build_skills.py`.
- Keep `SKILL.md` under 500 lines. Put detail in `references/`.
