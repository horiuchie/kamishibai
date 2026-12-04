---
name: "kamishibai"
description: "Turn a specification, discussion, or technical process into a short illustrated story with dialogue and Mermaid diagrams. Show the story in chat and provide an HTML copy. Use this skill for requests such as “Make this into a picture story,” “Explain this spec as a comic,” or “Show what we decided in the meeting through dialogue and diagrams.”"
---

# kamishibai

Use a kamishibai, or picture story, to explain a specification, a discussion, or how something works. Start with one question the reader should be able to answer by the last page.

- **Panels** use Mermaid diagrams with characters. Set `look: handDrawn` for every diagram. Choose a sequence diagram for a conversation or a use case diagram to introduce the cast.
- **Pages** arrange the panels in HTML. Write the pages and their panels. The template supplies the shared CSS and JavaScript. [Slide template](assets/slides.html)
- **Narration** adds a sentence when the dialogue needs context or a reason for what happens.

Use simple language and keep the explanation accurate.

## 1. Read the request

- Identify the topic, audience, language, permitted terminology, and output format.
- If the audience is unspecified, write for someone encountering the topic for the first time. These instructions are in English. Write the story in the language the user requests. If they leave the language unspecified, use the language of their request for headings, dialogue, captions, and diagram labels.
- If the user identifies an audience, choose vocabulary and analogies that draw on that audience’s experience.
- Ask a question only if the answer would substantially change the explanation. Otherwise, proceed with reasonable assumptions.
- If the user specifies terms you can use, such as “browser” and “server,” introduce any other technical term with an analogy.
- By default, show the complete story in the chat reply and create an HTML file with the same pages.
- Honor requests for chat only or HTML only. If the user requests a Markdown file, deliver a single `.md` file as described in section 6.

## 2. Plan the story

For a specification, check the conditions and exceptions in the source material. Put two concrete scenes side by side that show how changing one condition changes the outcome. For a discussion, use the participants’ remarks or the minutes to identify their reasons, what they agreed on, and what remains open. Leave open questions open at the end of the story.

1. Choose one sentence the reader should remember about each concept. For an authorization code, picture a claim ticket that can travel through an exposed route while the access pass stays safe.
2. Choose scenes that show the answer. For inventory reservation, show two shoppers seeing “1 left” on their screens, followed by the store setting that last item aside for one order.
3. Keep analogies within a single setting. When the reader already knows the situation, show it directly.
4. Keep important qualifications. For example, when explaining OAuth 2.0, attribute the authentication nonce to OpenID Connect.
5. When the story depends on a current recommendation or the latest specification, verify the facts if sources are available.

## 3. Write the explanation

- Open a short story with a question such as “Both shoppers see one mug left. Who gets it?” Add background before the scene only when the reader needs it.
- To explain a process, show the problem, its numbered steps, and what the process protects. Restate it with a familiar example. For a specification, show the conditions and their outcomes. For a discussion, show the reasons behind the options and the meeting’s conclusion.
- Introduce a technical term once, when it first appears, in the form “claim ticket (authorization code).”
- Keep sentences short and give each one a single job.

## 4. Draw the panels in Mermaid

### Characters

- Start a short story with two characters interacting. Give each a role drawn from the subject. A specification might feature the person making a request and the person who decides it. A discussion might feature people arguing for different options.
- Invent your own characters and names, such as Yu, App Bot, the Gatekeeper, and Cat Burglar.
- Assign one emoji to each character and keep it consistent throughout, such as 👦 Yu, 🤖 App Bot, 💂 Gatekeeper, and 🐱 Cat Burglar.
- When a large cast makes roles hard to follow, introduce the characters on a separate page with a table or a use case diagram.

### Choose a diagram for the scene

| Scene | Diagram | Mermaid keyword |
| --- | --- | --- |
| Conversation or exchange at the heart of the story | Sequence diagram | `sequenceDiagram` |
| Cast introduction showing what each character can do and what the antagonist cannot do | Use case diagram | `usecase-beta` (Mermaid 12 or later) |
| A change in feelings, such as tension giving way to relief | User journey | `journey` |
| An object or a character changing state, such as a ticket being issued and then redeemed | State diagram | `stateDiagram-v2` |
| A “what if” decision or a planning meeting | Flowchart | `flowchart` |
| A synopsis or contents page | Timeline | `timeline` |

- Cover one concept per episode. Use one sequence diagram as the main conversation panel. Add up to two supporting panels when they help the reader understand.
- Keep a whole exchange in one panel. Splitting individual lines across panels forces you to declare the cast repeatedly.
- Choose diagrams that can show characters. Mind maps and pie charts fall outside this format.

### Sequence diagrams for dialogue

For a specification, show the request, the check, and the result. For a discussion, show the question, each participant’s reasoning, and the conclusion. Two or three lines of dialogue can carry a short scene.

| Story element | Mermaid syntax |
| --- | --- |
| Character | `actor ID as 👦 Name`. Use a short display name and letters for the ID. |
| Speech, request, or action | `A->>B: Dialogue` (solid line) |
| Reply or handoff | `B-->>A: Dialogue` (dashed line) |
| Thinking aloud or performing a task | `A->>A: ...` |
| Stage direction, location, or thought | `Note over A,B: ...` or `Note over N: ...` |
| Failure or refusal | `N-xG: ...` or `G--xN: ...` (arrow ending in a cross) |
| Number the steps | `autonumber` |
| Group characters in one setting | `box rgba(255, 214, 102, 0.18) 🏠 Yu's home` through `end`. Put only character declarations inside. |
| Color a scene | `rect rgba(255, 99, 71, 0.10)` through `end`. Use red tones for danger and blue for safety. |
| Highlight the speaker | `A->>+G: ...` and `G-->>-A: ...` |
| Introduce a character partway through | `create actor N as 🐱 Cat Burglar`. Address the next message to N, as in `A-->>N: ...`. |
| Have a character leave | `destroy N`. The next message must go to or come from N. |
| Show a failed plan | `break 😼 Cat Burglar's plan` through `end` |
| Show alternatives | `alt Knows the passphrase`, then `else Does not know it`, then `end` |

- Order the characters so arrows travel between the people involved without crossing others. Put the antagonist at the edge.
- Aim for about 40 characters or fewer per line of dialogue. Break a longer line with `<br/>`.

### Use case diagrams for cast introductions

- `usecase-beta` is a beta diagram type that requires Mermaid 12.0.0 or later. If the reader’s Mermaid version is older, use a `flowchart`. Write `Yu(["Yu"])` for a character, `Allow("...")` for an action, `subgraph` for the system boundary, and `-. reason .-x` for an action that fails.
- Write one statement per line. Declare every actor as `actor ID("👦 Name")`. Add `@{ type: hollow }` to the antagonist.
- Write a use case as `ID("...")` to show it in an oval. Give it a short label, about ten characters in Japanese. Enclose the system in `systemBoundary ID["Name"]@{ type: package }` through `end`. Put declarations inside the boundary and arrows outside it.
- Use `A --> B` for a relationship, `A -- "label" --> B` for a labeled relationship, and `A -- "reason" --x B` for a failed or unavailable action.
- When doing A always involves doing B, write `A ..> : include B`. When B is an optional addition to A under a particular condition, write `B ..> : extend A`.
- Enclose Japanese labels in double quotes. To highlight an important point, use a bold note such as ``note for Check "`**Check the pass here**`"``.

### User journeys for feelings

- Use `Scene: score: Character1, Character2`. Scores from 1 to 5 appear as faces ranging from unhappy to happy.
- A low score for the antagonist when their plan fails can show how the system protects someone else.
- Keep scene names short, roughly eight Japanese characters, to avoid clipping. A colon in a scene name would be read as a separator.

### State diagrams, flowcharts, and timelines

- **State diagrams.** Give a state a letter-based ID when its label includes Japanese text or emoji. For example, `state "🎟️ Issued" as Issued` declares a state, `Issued --> Used: Ticket redeemed` shows a transition, and `note right of Used: ...` adds a note.
- **Flowcharts.** Show a decision with `Q{"🪪 Have ID?"}` and the path taken with `Q -- No --> F`. A starburst such as `S@{ shape: bang, label: "😼 Stole the ticket!" }` marks an incident. Use `@{ shape: doc, label: "..." }` for a document.
- **Timelines.** Give each episode one line, such as `Episode 1 : Authorization code : Claim ticket for an access pass`.

### Color and appearance

- Always set Mermaid to `look: handDrawn`.
- For HTML, `mermaid.initialize` in `assets/slides.html` already sets `look: "handDrawn"`, the `base` theme, character and note colors, journey colors, and fonts. Panels inherit these settings. If you add front matter to change one panel’s colors, keep `look: handDrawn`.
- In chat and Markdown files, start each fenced `mermaid` block with this front matter.

```yaml
---
config:
  look: handDrawn
  theme: base
---
```

- Both `build.py` and the syntax checker in section 7 reject an explicitly different `look`. The syntax checker also requires each Markdown panel’s front matter to specify `look: handDrawn`.
- In Mermaid 12.4, the hand-drawn treatment is visible on flowcharts, state diagrams, and use case diagrams. Sequences, journeys, and timelines render with regular lines. Keep the setting on those panels so they can pick up support in later versions.
- Give colors a consistent meaning. Use blue or green for the protagonist’s side, red for danger or the antagonist, and yellow or orange for an important point. Include only the `classDef` rules a panel uses.

| Role | Mermaid class definition |
| --- | --- |
| Protagonist’s side | `classDef hero fill:#E3F2FD,stroke:#1565C0,stroke-width:2px,color:#0D47A1` |
| Success | `classDef safe fill:#E8F5E9,stroke:#2E7D32,stroke-width:2px,color:#1B5E20` |
| Antagonist or danger | `classDef bad fill:#FDECEA,stroke:#C62828,stroke-width:2px,color:#7F1D1D` |
| Important detail | `classDef key fill:#FFF8E1,stroke:#F9A825,stroke-width:3px,color:#5D4037` |
| Something that is gone | `classDef gone fill:#ECEFF1,stroke:#607D8B,stroke-dasharray:5 3,color:#37474F` |

- To color a use case boundary named `castle`, use `style castle fill:#F3EEFB,stroke:#7E57C2,stroke-width:2px`.

### Mermaid label syntax

- Mermaid treats `;` as a statement separator. Use commas or periods in labels.
- Avoid starting a label with `#` or `end`. Full-width parentheses are a safe option in Japanese labels.
- Put an emoji at the beginning of a display name or a line of speech. Keep IDs free of emoji.

## 5. Lay out the pages in HTML

### Page order

For a story with one question, set the scene and ask the question on page one. Show the answer on page two and end there. Aim for one panel per page.

When you need to explain several concepts in order, combine these pages as needed.

1. **Cover.** Use an `<h1>` for the title and a two-column table pairing each term with its meaning in plain language.
2. **Cast.** Introduce the characters in a table and a use case diagram.
3. **Episodes.** Give each episode a page of explanation and a page of comic panels.
4. **Analogy.** In a table, match every part of the analogy to its counterpart in the real system.
5. **Whole process.** Draw a sequence diagram with the real terms. Declare each role as a `participant`.
6. **Recap.** Summarize each concept in one line.

### HTML elements

Write a series of `<section class="page">` elements. The template provides the CSS and JavaScript.

| Element | Markup |
| --- | --- |
| Page (one slide) | `<section class="page"> ... </section>` |
| Heading | Use `<h1>` on the cover and `<h2>` on other pages. |
| Narration (black strip) | `<div class="narration">...</div>` |
| Panel grid | `<div class="wari">` for one column, `<div class="wari w2">` for two, or `<div class="wari w3">` for three |
| Panel | `<figure class="koma"> ... </figure>`. Use `koma full` for the whole row or `koma span2` for two columns. |
| Mermaid diagram | Put raw Mermaid source between `<script type="text/mermaid">` and `</script>`. Leave the diagram text unescaped. |
| Caption | `<figcaption>...</figcaption>` |
| Text panel | Use `<div class="text">` with `<p>`, `<ol>`, `<ul>`, or `<table>` for explanations and tables. |

- Sequence diagrams and journeys need room across the page. Use `full` or `span2` for these panels. A state diagram, flowchart, or use case diagram usually fits in one column.
- In a `wari w2` grid, start with a full-width sequence diagram. Follow it with a state diagram and text panel side by side, then a full-width journey. In a `wari w3` grid, a sequence diagram spanning two columns can sit next to a flowchart.
- On phones the layout switches to one column. Readers can scroll sideways inside a wide panel.
- Readers can turn pages with the left and right arrow keys or the space bar. The page number appears in the lower right. The print layout fits one slide on each portrait A4 sheet.

## 6. Deliver the story

For the chat reply, present each page in order with a numbered heading (such as `1/2`), its text, and its Mermaid panels in fenced `mermaid` blocks. If the chat client displays diagrams as raw code, present each panel’s dialogue or actions as readable text. For the HTML copy, reuse the same page text and diagram sources. Link or attach the generated HTML file at the end of the reply.

Set `SKILL_DIR` to the absolute path of the directory containing this `SKILL.md`.

1. In your working directory, create `pages.html` containing the page sections described in section 5.
2. Build the HTML with the bundled script. It uses only the Python 3 standard library. Pass `--lang en` for an English story. For a Japanese story, use the default (`ja`) or pass `--lang ja`. This option sets the HTML language and the reader’s status messages. Write the story text itself in the requested language.

   ~~~bash
   python3 "$SKILL_DIR/scripts/build.py" pages.html "Reserving the last mug" story.html --lang en
   ~~~

3. For an offline copy, append `--static` to the same command. The script embeds `assets/mermaid-12.4.1/mermaid.min.js` in `story.static.html`. You can build and read this copy offline. When a reader opens the file in a browser with JavaScript enabled, the browser draws each panel as SVG.
4. The regular HTML loads Mermaid 12.4.1 from a CDN when opened. To use a different copy of the same version, set `MERMAID_URL` to a filename relative to the output directory (for example, `mermaid.min.js`) or to a URL. For `--static`, the script embeds the specified file. An offline build needs a network connection only if you explicitly specify a remote URL.

If a shell is unavailable, assemble the regular HTML in a single file from the bundled template. Replace `{{LANG}}` with `en` or `ja`, `{{TITLE}}` with the title, and `{{MERMAID}}` with `https://cdn.jsdelivr.net/npm/mermaid@12.4.1/dist/mermaid.min.js`. HTML-escape the title and the URL. Replace `<!-- PAGES -->` with your page sections. [HTML template](assets/slides.html)

For Markdown, deliver one `.md` file using the page order from section 5. Put each panel in a fenced `mermaid` block, then write explanations and tables in Markdown. Start each panel with the `look: handDrawn` front matter from section 4.

## 7. Check the story

- Read the explanation without the analogy. Does it still describe how the real system works?
- If you used an analogy, can the reader match each part to the real thing it represents?
- Does every panel use the hand-drawn setting (`look: handDrawn`)?
- To check an HTML draft, run the command below. It checks for pages and panels, empty panels, and any explicit `look` values. On success it prints the page and panel counts without writing a file. Building the HTML runs the same checks.

~~~bash
python3 "$SKILL_DIR/scripts/build.py" --check pages.html
~~~

To check the Mermaid syntax in HTML or Markdown, use `check.mjs` with Node.js 22.12 or later. The first time, copy the checker into a temporary directory and install its dependencies there.

~~~bash
CHECK_DIR=$(mktemp -d)
cp "$SKILL_DIR/scripts/check.mjs" "$CHECK_DIR/"
npm install --prefix "$CHECK_DIR" mermaid@12.4.1 jsdom@26 marked@16 yaml@2
node "$CHECK_DIR/check.mjs" pages.html
~~~

- For Markdown, pass the `.md` file as the last argument. If the check fails, use the reported panel number and reason to correct the draft. Reuse the same `CHECK_DIR` for later checks.
- To check the appearance, open the offline HTML in your usual browser. At a width of 390 px, check that text is legible and wide panels scroll horizontally. For print, check the page count and diagram fit in an A4 portrait preview.

## 8. Example — two sales channels, one warehouse

An online store and a marketplace sell from the same warehouse. The marketplace stock feed lags by a few minutes. If both channels receive an order for the last unit, where should they confirm the reservation? That unit becomes a red mug in the story. Mina orders through the store, Sou orders through the marketplace, and one warehouse clerk handles both requests.

~~~html
<section class="page">
  <h1>Two screens, one red mug. Who gets it?</h1>
  <div class="narration">The marketplace stock feed lags by a few minutes, so Mina’s store screen and Sou’s marketplace screen can both show the warehouse’s last red mug. Both channels can accept an order request, but neither displaying “1 left” nor receiving a request reserves the mug.</div>
  <div class="wari">
    <figure class="koma full">
<script type="text/mermaid">
---
config:
  look: handDrawn
  theme: base
---
sequenceDiagram
    actor M as 🧑 Mina
    actor C as 📦 Clerk
    actor S as 👤 Sou
    par Through the store
        M->>C: One red mug, please!
    and Through the marketplace
        S->>C: I’d like the red mug!
    end
</script>
      <figcaption>Mina orders through the store and Sou through the marketplace. Where should they reserve the last unit so that the two channels cannot promise it twice?</figcaption>
    </figure>
  </div>
</section>

<section class="page">
  <h2>The clerk sets one mug aside</h2>
  <div class="narration">For each request, the shared warehouse checks available stock and records the reservation in one atomic operation, so only one order can claim the mug. Each channel confirms fulfillment only after the warehouse reports a successful reservation.</div>
  <div class="wari">
    <figure class="koma full">
<script type="text/mermaid">
---
config:
  look: handDrawn
  theme: base
---
sequenceDiagram
    actor M as 🧑 Mina
    actor C as 📦 Clerk
    actor S as 👤 Sou
    C->>C: One left. Set it aside for Mina.
    C->>C: Sou’s turn. None left.
    C-->>M: It’s yours, Mina!
    C-->>S: Sold out, Sou.
</script>
      <figcaption>The warehouse commits Mina’s reservation and the change from one available mug to zero together. When Sou’s order is checked, no stock is available to reserve.</figcaption>
    </figure>
  </div>
</section>
~~~
