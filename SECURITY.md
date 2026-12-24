# Security policy

## Report privately

Use GitHub's private vulnerability reporting: open the repository concerned, go to **Security**, then **Report a vulnerability**. Please don't open a public issue, pull request or discussion for it.

Say what you found, how to reproduce it and what an attacker gains. Leave out real credentials, session cookies, tokens, live malware and unredacted logs; saying where they appear is enough.

There is no bounty and no promised answer time.

## What is worth a report

APIARY is a honeypot. Invented credentials, fictional organizations and attack signatures are in these repositories on purpose, and a decoy that accepts a bad password is doing its job.

Please do report:

- a way out of a decoy or a sandbox, or a way to use one against others;
- a way to recognize a decoy as one;
- a real secret anywhere in a repository, image or release;
- a way to get past the sign-in or past a check that guards a build or release.

## Supported versions

Fixes go to the current `main` branch and, where a repository publishes releases, to the newest one.

A repository with its own security policy says more, and that one applies there.
