<div align="center">

# 🎣 claude-phishing-analyzer

**A Claude Skill that tells you if an email is phishing, without clicking anything.**
Give it a saved email (`.eml`) or its headers and get a clear verdict, the reasons in plain
language, and what to do next, in English, Arabic and six more languages.

[![Tests](https://github.com/Ahmad-Tarawneh/claude-phishing-analyzer/actions/workflows/test.yml/badge.svg)](https://github.com/Ahmad-Tarawneh/claude-phishing-analyzer/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
![Zero dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Offline](https://img.shields.io/badge/network-never%20used-blueviolet)
![Claude Skills](https://img.shields.io/badge/Claude-Skills-D97757)

</div>

---

## Why

The analysis is **offline and deterministic**: it never opens a link or an
attachment, and a test blocks all network access during analysis to prove
it. Claude then explains the result and helps you act. It also covers what
most phishing tools ignore: **Arabic phishing, and UAE / GCC / Jordanian banks,
telecoms and government services**.

```text
$ python3 analyze_email.py phish-arabic-bank.eml
# 🔴 Likely phishing (risk score 100/100)
From: بنك الإمارات دبي الوطني <alerts@emiratesnbd-ae-secure.com>
Authentication: SPF softfail · DKIM none · DMARC fail
🟠 DMARC failed
🟠 Sender domain imitates Emirates NBD: emiratesnbd-ae-secure.com
🟠 Pressure tactics: credentials, payment, threat, urgency
   threat: "تم تعليق حسابك" · urgency: "عاجل" · credentials: "تحديث بياناتك"
🟡 Shortened link (bit.ly)
```

## What it checks

| Area | Checks |
|---|---|
| **Sender** | SPF / DKIM / DMARC; Reply-To hijack (CEO and invoice fraud); free-mail "CEO / HR / IT Support"; display-name tricks such as `"PayPal" <x@gmail.com>`, `lRS.GOV`, and `Oᥙtlοok` written with Greek and Tai Le letters |
| **Look-alike domains** | `paypa1`, `rnicrosoft`, `arnazon`, punycode `xn--pple`, brand names inside other domains (`paypal.com.verify-login.xyz`), and look-alikes of **your own company's domain** (`gulfstar-tradlng.ae`) |
| **Links** | Text shows one site but the link goes to another; raw IP links; `user@host` trick; shorteners; free hosting and form builders; abuse of Bing, Google, LinkedIn and Facebook redirectors; `javascript:` / `data:` links |
| **Content** | Password forms inside the email, scripts, meta-refresh, QR-code "quishing", fake-invoice **callback scams** with phone numbers, and **hidden instructions aimed at AI assistants** |
| **Language** | Urgency, credential, payment, threat, reward and BEC cues in English, **Arabic**, French, German, Portuguese, Spanish, Dutch and Italian |
| **Attachments** | `invoice.pdf.exe`, executables and scripts, macro documents, HTML/SVG login pages, archives (password-protected ones rated higher), PDFs with JavaScript, files whose real type doesn't match their name, and SHA-256 hashes |
| **Output** | Verdict, 0-100 score, reasons, reassuring signs, defanged IOCs, and next steps (what to do if you clicked, typed a password, opened a file or paid) |

**Brands:** around 100 global brands plus Emirates NBD, ADCB, FAB, Mashreq,
RAKBANK, ADIB, DIB, CBD, e& / Etisalat, du, Zain, stc pay, Aramex, Emirates
Post, UAE PASS, Dubai Police, Salik, DEWA, RTA, TAMM, MOHRE, ICP, Arab Bank,
Al Rajhi, noon, Careem, talabat and more. Adding one is a [one-line PR](CONTRIBUTING.md).

## 🧪 How it's tested

- **20 crafted emails, 20/20 correct.** 12 are legitimate but built to look risky: a real Microsoft sign-in alert, a password reset, an "URGENT" university deadline, a last-chance sale, a Google Docs share with a different Reply-To, an Arabic phone bill. 8 are phishing: an Arabic bank phish, CEO gift-card fraud, a look-alike of the recipient's domain, QR/MFA, IDN plus an HTML attachment, malware attachments, a PayPal credential form, and hidden AI-assistant instructions.
- **300 real emails** from the [phishing_pot](https://github.com/rf-peixoto/phishing_pot) honeypot, in many languages: **0 crashes, 70 % flagged** (28 % "Likely phishing", 42 % "Suspicious"). Most of the rest are marketing spam and casino promos, not phishing.
- **71 pytest cases** on Python 3.10–3.13 in CI, including the no-network test.
- **Honest limit:** the false-positive rate on a large set of real legitimate mail hasn't been measured yet. Treat "Suspicious" as "verify through another channel", not "malicious". Contributions of anonymised test cases are welcome.

## 📦 Install

**Claude Code (plugin marketplace)**
```bash
/plugin marketplace add Ahmad-Tarawneh/claude-phishing-analyzer
/plugin install phishing-email-analyzer@claude-phishing-analyzer
```

**Claude Code (manual)**
```bash
git clone https://github.com/Ahmad-Tarawneh/claude-phishing-analyzer
cp -r claude-phishing-analyzer/skills/phishing-email-analyzer ~/.claude/skills/
```

**Claude.ai / desktop app:** download [`dist/phishing-email-analyzer.skill`](dist/phishing-email-analyzer.skill)
and upload it where you manage skills in Claude's settings. It needs code execution enabled.

**Just the script:**
```bash
python3 skills/phishing-email-analyzer/scripts/analyze_email.py suspicious.eml
python3 skills/phishing-email-analyzer/scripts/analyze_email.py headers.txt --format json
```

**Getting the .eml:** Gmail → ⋮ → *Download message* · Outlook web → ⋯ → *Save as* ·
Apple Mail → File → *Save As (Raw Message Source)*. More in
[`references/getting-the-email.md`](skills/phishing-email-analyzer/references/getting-the-email.md).

## 💬 Try these prompts
- "Is this email from my bank real?" *(attach the .eml)*
- "هل هذا البريد احتيالي؟" *(attach the .eml: it answers in Arabic)*
- "Our finance team got this 'new bank details' email from a supplier. Check it."
- "I already clicked the link and typed my password. What now?"

## Related
- [claude-netsec-skills](https://github.com/Ahmad-Tarawneh/claude-netsec-skills): network config auditor and CCNA lab builder
- [claude-pcap-analyzer](https://github.com/Ahmad-Tarawneh/claude-pcap-analyzer): packet capture analysis without Wireshark

## ⚠️ Disclaimer
A triage aid, not a guarantee. Brand names are used only to detect
impersonation; this project isn't affiliated with any of them or with Anthropic.

## 📄 License
[MIT](LICENSE) © 2026 Ahmad Altarawneh. If it helped you, a ⭐ helps others find it.
