# Privacy policy

How Wildstyle handles personal data, written to meet the EU General Data Protection Regulation (GDPR, Regulation (EU) 2016/679) and the Italian Personal Data Protection Code (Legislative Decree 196/2003).
Short version: Wildstyle is a set of colour files, it sends nothing anywhere, and the author receives no data from it. [Versione italiana](PRIVACY.it.md).

- 🟢 [In short](#in-short)
- 🧑 [Who is responsible](#who-is-responsible)
- 💻 [What Wildstyle does on your computer](#what-wildstyle-does-on-your-computer)
- 📦 [Downloading and installing](#downloading-and-installing)
- 💬 [When you contact the author](#when-you-contact-the-author)
- ⚖️ [Your rights](#your-rights)
- 🧒 [Children](#children)
- 🔄 [Changes to this policy](#changes-to-this-policy)

Last updated: 26 December 2026, for palette 1.0.0 and 77 ports.

## In short

- Wildstyle is made of theme files: stylesheets, colours, settings, pictures and a few small scripts such as shell prompts. It contains no analytics, advertising, tracking, crash reporting or update check, and no port is allowed to load anything from the network.
- There are no accounts and no cookies.
- Whatever app you theme with Wildstyle keeps working on your data as before. Wildstyle changes how it looks, not what it does with your notes or files.
- The author only gets personal data if you choose to contact them, for example by opening an issue on GitHub.

## Who is responsible

Wildstyle is written and maintained by **HexRelic**, a private individual who publishes the project under that name. For the personal data described in [When you contact the author](#when-you-contact-the-author), HexRelic is the data controller.

Contact for privacy requests and anything private: [roundish-old-comic@duck.com](mailto:roundish-old-comic@duck.com). You can also use the project's GitHub page, https://github.com/HexRelic/wildstyle, where the private form under **Security**, **Report a vulnerability** is read only by the maintainer.

There is no data protection officer: one isn't required for a project that processes no personal data on a large scale (Article 37 GDPR).

## What Wildstyle does on your computer

- **The Obsidian port** is a CSS file that Obsidian reads from your vault's `.obsidian/themes/Wildstyle/` folder. It tells Obsidian how to draw things; it can't read your notes, run code, or send anything. It contains no `@import`, no `url()` and no address of any server, so using it causes no network traffic.
- **The other ports** are themes and settings that you copy into the folders of your apps. A few contain code, because the app needs it: the shell prompts ask git for the name of the current branch and show it to you, the Conky card shows your computer's name and load on your own screen, the lock screen asks for the date, and the SDDM and Plymouth themes draw the field for your password, while SDDM and Plymouth themselves handle what you type. None of them stores anything or connects to the network. [SECURITY.md](../../SECURITY.md) lists them.
- **The palette files** (`palette.json`, `blends.json`, `wildstyle.css`, the GIMP palettes) are colour lists that you copy into other tools yourself.
- **The palette tool** (`tools/palette.py`) runs only when you start it. It reads `palette.json` and writes files inside the repository folder, and it never connects to the network.

Fonts named by the ports are looked up on your system; nothing is downloaded. To remove a port, pick another theme, then delete its files and the lines you added for it.

## Downloading and installing

You get Wildstyle from GitHub, by cloning the repository or downloading it as a zip. GitHub sees the request (including your IP address) and handles it under its own [privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement). The author only sees aggregate figures that GitHub shows to repository owners, such as the number of clones and visits, never who you are.

Wildstyle may also reach you through other channels, which handle data under their own policies:

- Obsidian's community theme browser, if the Obsidian port is listed there: Obsidian downloads the theme from GitHub when you install or update it.
- LinuxRicer, which bundles the Obsidian theme and the palette. See LinuxRicer's own privacy policy.

## When you contact the author

If you write to the author by email, or open an issue, comment, send a pull request or file a private report on GitHub, the author receives what you choose to send: your email address or GitHub username and profile, the text, and any attachment (for example a screenshot).

- **Purpose:** answering you, fixing problems, and keeping a record of the project's development.
- **Legal basis:** the author's legitimate interest in maintaining the project and replying to the people who use it (Article 6(1)(f) GDPR). You don't have to provide anything; without it, the author just can't answer.
- **Who else sees it:** issues, comments and pull requests are public on GitHub. Private reports are visible only to the maintainer. GitHub, Inc. hosts the project and processes this data as an independent controller under its own [privacy statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement), including transfers outside the European Economic Area with the safeguards described there. Emails pass through DuckDuckGo's Email Protection forwarding service, which doesn't keep them, to the author's private mailbox; the email providers involved handle messages only to deliver and store them. The author does not sell or share your data with anyone else.
- **How long:** public issues and pull requests stay as part of the project's history for as long as the project exists. Emails and private reports are deleted when they're no longer needed to handle the matter, at the latest two years after it's closed. You can ask for your data to be removed at any time (see [Your rights](#your-rights)); you can also edit or delete your own comments on GitHub yourself.

Screenshots of a themed app can show note titles, file names or your user name. Check them before you attach them to a public issue.

No automated decisions or profiling are made about you.

## Your rights

Under Articles 15 to 22 GDPR you can ask the author for access to your personal data, its rectification or erasure, restriction of processing, data portability, and you can object to processing based on legitimate interest. Write to [roundish-old-comic@duck.com](mailto:roundish-old-comic@duck.com) (or use the channels in [Who is responsible](#who-is-responsible)). The author may ask for information to confirm your identity when that's needed to know which data is yours. You'll get an answer within one month, extendable by two further months for complex requests (Article 12 GDPR). Requests are free of charge.

Since Wildstyle itself sends nothing, the author holds no data about how you use it.

You also have the right to lodge a complaint with a supervisory authority (Article 77 GDPR): in Italy the Garante per la protezione dei dati personali, https://www.garanteprivacy.it, or the authority of the EU country where you live or work.

## Children

Wildstyle collects no personal data from anyone, children included. Contacting the author happens on GitHub, which has its own minimum age.

## Changes to this policy

If the way Wildstyle handles data ever changes, this policy is updated before the change is released, with a new date at the top. The complete history of the text is in the project's git repository.

This policy is also available in Italian. If the two versions differ, the Italian one prevails.
