# kamishibai

**English** · [日本語](README.ja.md)

A *kamishibai* is a Japanese picture story told one card at a time. This skill turns specifications, discussions, and complex topics such as technology and law into illustrated stories.

Each story uses everyday analogies, short conversations, and Mermaid diagrams to answer one question. When an AI’s explanation is dense with jargon, following the story scene by scene makes the main point easier to grasp.

By default, you can read every page in the chat reply and open an HTML copy of the same story.

## Install in Codex

Paste this message into a Codex chat.

```text
$skill-installer Install the skill from https://github.com/horiuchie/kamishibai/tree/main/kamishibai
```

Once installed, try `$kamishibai` in your next Codex message.

```text
$kamishibai If I switch plans in the middle of the month, how much do I pay for each plan? Explain it in two cards.
```

## Install in Claude Code

With Node.js 22.20 or later installed, run this command from the project where you want to use the skill. To use it across all your projects on this computer, add `--global`. [Skills CLI guide](https://github.com/vercel-labs/skills#install-a-skill)

```sh
npx skills add horiuchie/kamishibai --skill kamishibai --agent claude-code
```

Open Claude Code in that project and type `/kamishibai` followed by your question.

```text
/kamishibai If I switch plans in the middle of the month, how much do I pay for each plan? Explain it in two cards.
```

## Explaining technical terms through stories

Take OAuth 2.0 and OpenID Connect as an example.

- **PKCE (OAuth 2.0) is like protecting a claim ticket with a secret phrase.** The app creates a fresh secret phrase (`code_verifier`). At first it gives the clerk only a value calculated from the phrase (`code_challenge`). When the app redeems its claim ticket (the authorization code), it tells the clerk the phrase. The clerk repeats the calculation and hands over the pass if the values match. Someone who finds the ticket still needs the secret phrase to use it. [PKCE specification, S256 method](https://www.rfc-editor.org/rfc/rfc7636.html#section-4.6)
- **A nonce (OpenID Connect) is an order number for this sign-in.** The app puts a fresh order number on each sign-in request and keeps a copy. When the identity provider sends back proof of who signed in (the ID token), the app checks the number against its copy. A reply from an earlier sign-in carries a different number. [OpenID Connect specification](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation)

## A conversation with Codex

An online store and a marketplace sell from the same warehouse. The marketplace stock feed runs a few minutes behind. When both channels receive an order for the last unit, where should the reservation be confirmed? The screenshot shows the Mermaid diagram rendered inside an actual Codex reply.

Mina orders a red mug through the store. Sou orders the same mug through the marketplace. The clerk setting the last mug aside for one order represents the shared warehouse checking stock and recording the reservation in one operation.

![A reader asks how to prevent double reservations across a store and a marketplace. In the first card of the Codex reply, Mina and Sou order the last red mug through different channels from the same warehouse clerk.](docs/images/codex-inventory-en-chat.png)

## Two-page stories

| Topic | The question the story answers |
| --- | --- |
| OAuth 2.0 | How can you let another app read your photos without giving it the password to your photo account? [Read the story](examples/oauth2/en/oauth2-manga-offline.html) · [日本語で読む](https://horiuchie.github.io/kamishibai/examples/oauth2/oauth2-manga-offline.html) |
| Billing | If you switch plans in the middle of a month, which dates and charges appear on your invoice? [Read the story](examples/billing/en/billing-manga-offline.html) · [日本語で読む](https://horiuchie.github.io/kamishibai/examples/billing/billing-manga-offline.html) |
| Inventory reservation | If the marketplace stock feed lags and both channels receive an order at once, where should the reservation be confirmed to avoid selling the last unit twice? [Read the story](examples/inventory-reservation/en/inventory-reservation-manga-offline.html) · [日本語で読む](https://horiuchie.github.io/kamishibai/examples/inventory-reservation/inventory-reservation-manga-offline.html) |

To read offline, open a `*-manga-offline.html` file on GitHub and select **Download raw file**. Each story folder contains the Japanese edition and an `en/` folder for the English edition. [Browse the HTML files](examples/)
