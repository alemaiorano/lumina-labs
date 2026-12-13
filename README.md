# Lumina Labs

[Leia em português](README.pt.md)

Try a free exercise right here. Decide what you would change, then open the suggested answer. No installation required.

## The policy says 5 business days. The AI answer says 14. Would you release it?

**Policy:** refunds are processed within 5 business days after approval. **AI answer:** refunds are processed within 14 business days. What would you change before releasing the answer?

<details>
<summary>See the suggested answer</summary>

Block the answer. The policy supports 5 business days. The deadline also starts **after approval**. A check that looks for matching words can accept the right number while missing that condition.

</details>

[Reuse the refund test case](samples/refund-test-case.md) · [Free exercises by course](samples/README.md)

## Five tasks for you or your coding agent

Open the full repository locally. Try asking: “Read AGENTS.md and check which booking slip keeps the right room name. Show your evidence.” To adapt an exercise, try the room rename in the [contributor guide](AGENTS.md). [Task index (JSON)](catalog/skills.json)

[Read a public lesson and apply it to your case](READING.md)

### Can your agent catch a misleading refund answer?

Decide on six fictional answers and compare your choices with a word check. Run offline with Python 3.10+ or ask your coding agent to follow the instructions.

```sh
python3 -B labs/assertion-gate/challenge.py --lang en
```

[Agent instructions](labs/assertion-gate/SKILL.md) · [Lab instructions](labs/assertion-gate/README.md) · [Related course](https://lumytics.com/courses/offers/eval-complete/?utm_source=lumina-labs&utm_medium=referral&utm_campaign=agent-practice&utm_content=github-assertion-gate-en)

### Same summary, different recipient. Does approval carry over?

Ask your coding agent to read `labs/approval-scope/SKILL.md` and compare the internal group with an external partner. Get a side-by-side decision record without sending a message. To play solo, fill in the worksheet twice.

[Agent instructions](labs/approval-scope/SKILL.md) · [Approval worksheet](samples/agent-approval-record.md) · [Related course](https://lumytics.com/courses/governed-agent-operations/?utm_source=lumina-labs&utm_medium=referral&utm_campaign=agent-practice&utm_content=github-approval-scope-en)

### Can you find the room with just the printed slip?

Compare the room name on screen and in print simulation. Change rooms and check for an old name. Use a recent browser or a coding agent with a local browser.

[Agent instructions](labs/booking-slip/SKILL.md) · [Compare two booking slips](https://lumytics.com/labs/en/booking-slip/) · [Related course](https://lumytics.com/courses/experience-quality-harness/?utm_source=lumina-labs&utm_medium=referral&utm_campaign=agent-practice&utm_content=github-booking-slip-en)

### Does the invoice total match both lines?

Check three invoices, compare with the answer key, then decide on a new invoice on your own.

[Agent instructions](labs/invoice-total/SKILL.md) · [Read a public lesson and apply it to your case](READING.md) · [Related course](https://lumytics.com/courses/governed-agent-operations/?utm_source=lumina-labs&utm_medium=referral&utm_campaign=agent-practice&utm_content=github-invoice-total-en)

### Who is missing from the averages?

Start with the fictional CSV. Compare missing measurements in two groups and write a result that says how many people contributed to each average.

[Agent instructions](labs/missing-measurements/SKILL.md) · [CSV](samples/data/missing-measurements.csv) · [Review missing measurements](samples/missing-measurements.md) · [Related course](https://lumytics.com/courses/applied-health-statistics/?utm_source=lumina-labs&utm_medium=referral&utm_campaign=agent-practice&utm_content=github-missing-measurements-en)

## Practice in your browser

Open a free interactive exercise on the Lumina site. To keep a copy of the files, choose Code → Download ZIP on GitHub.

[Open the exercise index](https://lumytics.com/labs/en/)

[Try the refund exercise](https://lumytics.com/labs/en/refunds/) · [Review missing measurements](https://lumytics.com/labs/en/health/) · [Check an agent’s approval](https://lumytics.com/labs/en/governance/) · [Compare two booking slips](https://lumytics.com/labs/en/booking-slip/)

## Test the refund answer in Python

Run this command from the repository root. The exercise uses fictional data and runs offline with the Python standard library. No API key required.

```sh
python3 labs/assertion-gate/assertion_gate.py --lang en
```

The first run shows `HOLD`. The notebook changes 14 to 5. Both answers then pass the word check (`PROMOTE`), but neither says when the clock starts. What would you test next?

[Lab instructions](labs/assertion-gate/README.md) · [Try it in the notebook](labs/assertion-gate/assertion-gate.ipynb)

## Choose your course or pack

**Start here.** Choose Core for a no-code foundation, a specialty for Core plus one application track, or Full Harness for all eight tracks. The four standalone courses address separate work, and AI Coding OS is an installable skills pack.

**What you get.** The courses include a ZIP download with lessons in Portuguese and English. Open the lessons in a browser and check the offer for practice requirements. AI Coding OS comes as a separate download with English materials.

### Start with the method

- **[Judge-Driven Harness Core](https://lumytics.com/courses/offers/core/)**. Learn how to justify a release decision from evidence. The main path works without code, with optional Python practice. [Try the case](samples/README.md#core) · [Buy on Hotmart](https://pay.hotmart.com/?off=67fdsxcb)

- **[The Full Judge-Driven Harness](https://lumytics.com/courses/vitrine/#offer-full-harness)**. Use eight areas of practice to make one release decision, from answer quality and safety to evaluation data and costs. [Try the case](samples/README.md#full-harness) · [Buy on Hotmart](https://pay.hotmart.com/?off=47sschle)

### Apply the method to your specialty

- **[Ship LLM Apps on Evidence](https://lumytics.com/courses/offers/eval-complete/)**. Build evaluations that trace failures back to retrieval, the answer or the release rule. Includes Core. [Try the case](samples/README.md#eval-complete) · [Buy on Hotmart](https://pay.hotmart.com/?off=zlmpjbkt)

- **[Agentic Coding Harness](https://lumytics.com/courses/offers/coding-complete/)**. Specify what a coding agent may change. Review the changes and tests, and plan how to undo them. Includes Core. [Try the case](samples/README.md#coding-complete) · [Buy on Hotmart](https://pay.hotmart.com/?off=lhebjuwa)

- **[Securing LLM Apps](https://lumytics.com/courses/offers/security-complete/)**. Turn security boundaries into defensive checks you can reproduce and review. Includes Core. [Try the case](samples/README.md#security-complete) · [Buy on Hotmart](https://pay.hotmart.com/?off=6c6sishb)

- **[Dogfooding](https://lumytics.com/courses/offers/dogfooding-complete/)**. Write a regression test for a failure you found while using your own product. Includes Core. [Try the case](samples/README.md#dogfooding-complete) · [Buy on Hotmart](https://pay.hotmart.com/?off=dde04o38)

- **[Synthetic Users & Personas](https://lumytics.com/courses/offers/synthetic-complete/)**. Design simulated scenarios that help you choose what to test with real users. Includes Core. [Try the case](samples/README.md#synthetic-complete) · [Buy on Hotmart](https://pay.hotmart.com/?off=r6kkpeh1)

- **[The Data Flywheel](https://lumytics.com/courses/offers/data-complete/)**. Turn reviewed examples into evaluation data and protect the cases used for independent checks. Includes Core. [Try the case](samples/README.md#data-complete) · [Buy on Hotmart](https://pay.hotmart.com/?off=g278kkug)

- **[The Cost & Latency Harness](https://lumytics.com/courses/offers/cost-complete/)**. Compare cost, speed and quality against explicit constraints before choosing a configuration. Includes Core. [Try the case](samples/README.md#cost-complete) · [Buy on Hotmart](https://pay.hotmart.com/?off=nff1fqnh)

### Standalone courses

- **[Applied Statistics for Health Research](https://lumytics.com/courses/applied-health-statistics/)**. Work from a research question to a transparent analysis and interpretation, with Python and R practice. [Try the case](samples/README.md#applied-health-statistics) · [Buy on Hotmart](https://pay.hotmart.com/?off=upe6rst6)

- **[AI Product Development Harness](https://lumytics.com/courses/ai-product-development-harness/)**. Define what an AI product should do, build and test it, then write a handoff another person can check. [Try the case](samples/README.md#ai-product-development-harness) · [Buy on Hotmart](https://pay.hotmart.com/?off=cyzdf12o)

- **[Governing Agent Actions](https://lumytics.com/courses/governed-agent-operations/)**. Specify the authority, scope and confirmation needed before a tool-using agent acts. [Try the case](samples/README.md#governed-agent-operations) · [Buy on Hotmart](https://pay.hotmart.com/?off=8bvx22b1)

- **[Experience Quality Harness](https://lumytics.com/courses/experience-quality-harness/)**. Collect keyboard, screen and structural evidence to review a web journey. [Try the case](samples/README.md#experience-quality-harness) · [Buy on Hotmart](https://pay.hotmart.com/?off=5rpgdin8)

### Toolkit for coding agents

- **[AI Coding OS · 18 skills for coding agents](https://lumytics.com/en/resources/ai-coding-os/)**. Install and adapt Markdown workflows for recurring engineering tasks. The pack materials are in English. [Try the case](samples/README.md#ai-coding-os) · [Buy on Hotmart](https://pay.hotmart.com/?off=kb5l89qw)

The offer pages describe the contents and requirements. Hotmart shows the current total before payment.

The sample code and materials in this repository are under the [MIT license](LICENSE).
