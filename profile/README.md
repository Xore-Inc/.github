<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Xore-Inc/.github/main/profile/assets/header-dark.svg">
  <img src="https://raw.githubusercontent.com/Xore-Inc/.github/main/profile/assets/header-light.svg" alt="APIARY. How far did they get?" width="440">
</picture>

**APIARY is a self-hosted honeypot for people who want to see what attackers really do: it offers decoy services on your own hardware, records what visitors send them, and helps you work out what they were after.**

APIARY stands for Automated Payload Intelligence & Attacker Response. It is open source and maintained by [Xore](https://github.com/Xore) in the Xore Inc organization.

## How it works

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Xore-Inc/.github/main/profile/assets/how-it-works-dark.svg">
  <img src="https://raw.githubusercontent.com/Xore-Inc/.github/main/profile/assets/how-it-works-light.svg" alt="A visitor reaches a public server, which passes the connection through a WireGuard tunnel to decoys on your own hardware. What they record is stored and grouped, captured files are analysed in a lab, and the dashboard shows the result." width="320">
</picture>
</p>

The decoys stand in for things such as a Linux server, a Windows file share, a remote desktop, a mail server or an industrial controller. They are treated as already taken over: they hand over files and can't reach the database. Captured files never run on the servers, only in a sandbox. The [security model](https://github.com/Xore-Inc/APIARY/blob/main/docs/understand/security-model.md) says where each of these is enforced.

## Repositories

| Repository | What is in it |
|---|---|
| [APIARY](https://github.com/Xore-Inc/APIARY) | The platform: documentation, installation and how the parts are run together |
| [apiary-sensors](https://github.com/Xore-Inc/apiary-sensors) | The decoys, one folder each |
| [apiary-backend](https://github.com/Xore-Inc/apiary-backend) | The API the dashboard asks, and the background jobs |
| [apiary-dashboard](https://github.com/Xore-Inc/apiary-dashboard) | The web interface |
| [apiary-analysis](https://github.com/Xore-Inc/apiary-analysis) | What happens to a captured file or session |
| [apiary-sandbox](https://github.com/Xore-Inc/apiary-sandbox) | Isolated Linux and Windows machines in which samples run |
| [apiary-build](https://github.com/Xore-Inc/apiary-build) | Base images and shared CI |
| [auth-backend](https://github.com/Xore-Inc/auth-backend) | The look of the sign-in pages |
| [.github](https://github.com/Xore-Inc/.github) | This page and the files all repositories share |

## State of the project

APIARY is under active development, and layout and interfaces still change. It is being split from one repository into the ones above, so some parts exist in two places for now. There is no one-command installation of the whole system yet: the [quick start](https://github.com/Xore-Inc/APIARY/blob/main/docs/start/quick-start.md) brings up one decoy and its data path, without dashboard or sign-in.

## Where to start

- [What APIARY is](https://github.com/Xore-Inc/APIARY/blob/main/docs/start/overview.md), five minutes
- [Run one decoy and find its first event](https://github.com/Xore-Inc/APIARY/blob/main/docs/start/quick-start.md), on a test machine you can throw away
- [Deploying the whole system](https://github.com/Xore-Inc/APIARY/blob/main/docs/CGNAT-DEPLOYMENT.md): a machine at home, a server outside and a tunnel between them
- [How to open an issue](https://github.com/Xore-Inc/.github/blob/main/HOW-TO-OPEN-AN-ISSUE.md): a fault, an idea or a question
- [Contributing](https://github.com/Xore-Inc/.github/blob/main/CONTRIBUTING.md) and [getting help](https://github.com/Xore-Inc/.github/blob/main/SUPPORT.md)

## Report a security problem

Please don't open a public issue. Open the repository concerned, go to **Security**, then **Report a vulnerability**. If you don't know which one it is, [report it to APIARY](https://github.com/Xore-Inc/APIARY/security/advisories/new). Details: [security policy](https://github.com/Xore-Inc/.github/blob/main/SECURITY.md).

What a decoy does to look real is expected behaviour. A way to break out of it, to use it against others, or to tell it apart from the real thing is worth a report.
