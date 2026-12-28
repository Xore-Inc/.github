# How to open an issue

An issue is how you tell us about a fault, an idea or a question. You need a GitHub account. [Only the team opens pull requests](https://github.com/Xore-Inc/.github/blob/main/CONTRIBUTING.md), so an issue is the way in.

**A security problem never goes into an issue.** Report it privately: the [security policy](https://github.com/Xore-Inc/.github/blob/main/SECURITY.md) says how. A way to recognise one of our decoys as a decoy is a security problem too.

## 1. Pick the repository

| It is about | Repository |
|---|---|
| Installing and running APIARY, the documentation | [APIARY](https://github.com/Xore-Inc/APIARY/issues) |
| A decoy (sensor) | [apiary-sensors](https://github.com/Xore-Inc/apiary-sensors/issues) |
| The web interface | [apiary-dashboard](https://github.com/Xore-Inc/apiary-dashboard/issues) |
| The API and the background jobs | [apiary-backend](https://github.com/Xore-Inc/apiary-backend/issues) |
| What happens to a captured file or session | [apiary-analysis](https://github.com/Xore-Inc/apiary-analysis/issues) |
| The isolated machines in which samples run | [apiary-sandbox](https://github.com/Xore-Inc/apiary-sandbox/issues) |
| Base images and shared CI | [apiary-build](https://github.com/Xore-Inc/apiary-build/issues) |
| The look of the sign-in pages | [auth-backend](https://github.com/Xore-Inc/auth-backend/issues) |
| The page of the organization and the issue forms | [.github](https://github.com/Xore-Inc/.github/issues) |

**Not sure? Use [APIARY](https://github.com/Xore-Inc/APIARY/issues).**

## 2. Search first

Search the open **and** the closed issues of that repository: go to **Issues** and remove `is:open` from the search box. If it is already there, you don't need to open it again.

## 3. Choose a form

Press **New issue** and choose:

| You want to say | Form |
|---|---|
| Something behaves wrongly | **Bug** |
| Something is missing or awkward | **Idea or improvement** |
| The documentation didn't answer it | **Question** |

## 4. Write it

What helps most:

- what happened
- what you expected
- the steps to see it again
- the version or commit
- the exact error text, copied and not retold

### A good bug report

This one and the next one are made up.

> **Title:** Dashboard: the Download button on a session page does nothing
>
> **What happened:** I open a session and click **Download**. No file is saved. The browser console says `TypeError: Failed to fetch`.
>
> **What you expected:** The session is saved as a file.
>
> **How to reproduce it:** Sign in, open **Sessions**, open any session, click **Download**. It happens every time.
>
> **Version:** commit `1a2b3c4`, Firefox on Linux

### A bad one

> **Title:** doesn't work!!
>
> **What happened:** The dashboard is broken again. Please fix it as soon as possible.

Nobody can tell which page it is, what was done or what was seen.

## Never put these into an issue

- passwords, keys, tokens or session cookies
- your own IP addresses and domains
- captured data: what visitors sent to your decoys, and logs or files that contain it
- malware, or links to it
- anything that makes a decoy easier to recognise

Check your screenshots for the same things. Where an address is needed, write `192.0.2.1` or `example.org`.

## What happens next

A person reads your issue. There is no promised answer time. We write the fix ourselves.

If you know the cause, point to it. Links to lines in our source code are welcome: open the file on GitHub, press `y`, click the line number and copy the address. A proposed fix is welcome too, in words or as a short piece of code.

## What happens with what you send us

Read this before you send. Every issue form asks you to agree to it.

- We may use what you write in an issue, ideas and code included, in APIARY, in the free version and in paid ones. We may change it and publish it under our licences.
- There is no payment for it.
- Send only what is yours to give: no code copied from other projects or from an employer. If something comes from somewhere else, don't paste it: link to it and name its licence.
- If you don't want that, describe only the fault, without a proposed fix.
