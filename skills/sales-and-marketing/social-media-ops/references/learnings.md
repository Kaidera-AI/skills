# Learnings

General lessons for social channels and market listening. Each names a risk, the rule that answers it, and how to check the rule holds. What happened on a particular brand's channels, with its names, dates and counts, belongs in the log of the instance and never here.

### L01 · LinkedIn drops text after an unescaped character

- **Risk:** LinkedIn can answer success and still drop everything after an unescaped reserved character, including the link and the hashtags.
- **Rule:** escape every reserved little-text character before posting, and read back the live text to check it still ends the way the sent text ends.
- **Check:** post a test containing `( ) | { } _ *` and compare the read-back commentary.

### L02 · An API version lapses on a date

- **Risk:** when a pinned monthly version is retired, every LinkedIn call fails with 426 `NONEXISTENT_VERSION`.
- **Rule:** keep the version a setting, note its retirement date, and move it forward a month ahead.
- **Check:** a daily identity call with the pinned version header.

### L03 · A link in an X post costs more

- **Risk:** under pay-per-use pricing a post carrying a URL can cost many times more than one without.
- **Rule:** put the link in a reply to the post.
- **Check:** the developer console's usage by request type.

### L04 · An OAuth sign-in captures whoever is logged in

- **Risk:** a consent run saves tokens for whichever account the browser has open, not the one the app was meant for.
- **Rule:** after every token exchange, ask the platform who the token is, and refuse to save it when it is not the expected account.
- **Check:** the identity call before any write.

### L05 · A mirror that carries no picture makes picture rules moot, until it does

- **Risk:** a text-only mirror hides questions about picture credits. Once pictures are switched on, every credited picture needs a plan.
- **Rule:** keep credited pictures off any mirror that cannot carry the credit, and keep units approved as text only on a mirror text only there.
- **Check:** the approval request records which picture it drew on each mirror; the publisher attaches only that hash.

### L06 · Tools that promise reach share one failure

- **Risk:** tools that promise reach often depend on driving accounts through the UI or getting past blocks: cross-posting extensions, paid-unblocker scrapers, logged-in browser bots, spiders that ignore robots.txt.
- **Rule:** run the four-question vetting before anyone installs anything, and keep the idea rather than the code.
- **Check:** `vet` flags a tool of each kind on its own code.

### L07 · Many employers' job boards are not machine-readable within the rules

- **Risk:** many career sites draw their lists with scripts, load them through paths robots.txt disallows, or disallow all automated reading.
- **Rule:** keep unreadable accounts on the list with the reason; the gap is information for the owner.
- **Check:** the source health table in each report.

### L08 · A router can refuse a call it could afford

- **Risk:** when no `max_tokens` is sent, a router may reserve the model's whole output window and refuse a call the balance could have paid for.
- **Rule:** send `max_tokens` on every call, check the spendable credit (the lower of account credit and the key's own monthly limit) first, and abstain with a note below a floor.
- **Check:** the run writes an abstention file instead of errors.

### L09 · X's sign-in code is too short-lived for a relay

- **Risk:** X's sign-in code expires 30 seconds after the redirect, so an address relayed through a chat arrives dead. A paste-back sign-in that works for LinkedIn (codes live 30 minutes) does not work for X.
- **Rule:** check each platform's code lifetime before choosing a headless consent route; for X, a listener reached through an SSH tunnel, or a public callback on the host.
- **Check:** the consent completes within seconds of the approval, with no human in the relay.
