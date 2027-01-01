---  
**HEADLINE:** Security‑first updates and AI‑driven tooling reshape dev workflows  

The day’s most consequential threads converge on tighter authorization checks, AI‑augmented development, and smarter infrastructure observability. From a critical NocoBase fix that forces early failure at the auth boundary to Kubernetes exposing node‑drain status, teams gain clearer signals to act on. At the same time, AI models are being swapped, sandboxed, and even weaponized, prompting both productivity gains and fresh security concerns.  

## 🧑‍💻 Software Engineering  

### [Secure the Repository collection resolution path](https://dev.to/fredericktolliver/secure-the-repository-collection-resolution-path-4kkp)  
*Why it matters: a newly‑released patch stops unauthorized collection access in NocoBase’s database layer.*  

The fix addresses CVE‑2026‑163905, an incorrect‑authorization flaw in the `@nocobase/database` Repository that let callers inject `targetCollection` or `values.__collection` to bypass their permission scope. By rejecting unknown or unrelated target collections and conflicting selectors, the patch forces the request to fail at the authorization boundary rather than silently falling back to a caller‑provided name. This change makes misuse of the `uiSchemaTemplates:get` route—previously able to expose other users’ email addresses, roles, or even grant admin privileges—immediately visible to developers and auditors.  

Beyond the immediate security win, the patch illustrates a broader shift toward “fail‑fast” validation in ORM‑style libraries. Projects that previously relied on downstream checks will need to audit their own collection‑selection logic to avoid unexpected rejections, but they also gain a stronger guarantee that unauthorized data cannot slip through unnoticed.  

*Sources: [Dev.to](https://dev.to/fredericktolliver/secure-the-repository-collection-resolution-path-4kkp)*  

---  

### [How to print PDF sewing patterns: the tiling pipeline behind SewDraft](https://dev.to/jay_sewdraft/how-to-print-pdf-sewing-patterns-the-tiling-pipeline-behind-sewdraft-407m)  
*Why it matters: explains the geometry‑to‑PDF pipeline that lets a browser‑only app generate printable patterns.*  

SewDraft converts user‑supplied measurements into a set of closed‑path pieces, each enriched with metadata describing seam allowances, grain lines, and cut instructions. The app then runs a tiling algorithm that assembles these pieces into a home‑print PDF, an A0‑size copy‑shop file, a projector‑ready layout, and an SVG export. Because the entire flow occurs client‑side, the tool avoids any server‑side CAD processing, reducing latency and preserving user privacy.  

The article highlights two trade‑offs: while the client‑side pipeline eliminates backend costs, it also places the computational burden on the browser, which can strain low‑end devices when handling large or complex patterns. Developers looking to replicate this approach should consider progressive enhancement—offloading heavy rasterisation to a WebWorker or offering a server‑side fallback for very large designs.  

*Sources: [Dev.to](https://dev.to/jay_sewdraft/how-to-print-pdf-sewing-patterns-the-tiling-pipeline-behind-sewdraft-407m)*  

---  

### [Switching VS Code Inline Completion from GPT to Claude](https://dev.to/mtbdorion/switching-vs-code-inline-completion-from-gpt-to-claude-338i)  
*Why it matters: shows how to select a different LLM for GitHub Copilot’s inline suggestions.*  

The post walks through the exact steps: invoke the Command Palette, run **GitHub Copilot: Change Completions Model**, and pick Claude if it appears. The availability of Claude depends on the user’s Copilot plan, organization policy, and IDE version; simply typing “Claude” into the setting will not force the switch if the model isn’t offered. After selection, the Settings pane under *GitHub > Copilot: Selected Completion Model* confirms the active model, and the usual Tab shortcut continues to accept gray‑colored suggestions.  

This granular control matters for teams that wish to benchmark model performance or comply with data‑ residency requirements. However

## Quick Reads

---

- **[LeaderboardCoup Campaign Hijacks skills.sh Rankings with 10,000 Malicious Agent Skills](https://www.infoq.com/news/2027/01/malicious-skills-infostealer/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)** — A JFrog researcher uncovered a campaign that injected 10,000 malicious “agent skills” into the public skills.sh ranking site, manipulating its results. *Source: [InfoQ](https://www.infoq.com)*  

- **[Anthropic says it ‘unintentionally’ sent chat and location data to a third party](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)** — Anthropic disclosed that it mistakenly forwarded Claude chat titles and users’ location data to fraud‑prevention service Sift for more than two years. *Source: [The Verge](https://www.theverge.com)*  

- **[No Dumb Questions: What is an MCP server and why do I care?](https://stackoverflow.blog/2027/01/01/no-dumb-questions-mcp/)** — The “No Dumb Questions” column explains the role of an MCP (Microsoft Compute Provider) server and its relevance to developers handling distributed workloads. *Source: [Stack Overflow Blog](https://stackoverflow.blog)*  

- **[Laravel Rust and Go v0.7: Two-Factor Auth and API Tokens](https://laravel-news.com/laravel-rust-go-0-7-0?utm_medium=feed&utm_source=feedpress.me&utm_campaign=Feed%3A+laravelnews)** — Laravel Rust and Go 0.7 introduces built‑in two‑factor authentication and API‑token support, simplifying secure user verification in Laravel applications. *Source: [Laravel News](https://laravel-news.com)*  

- **[Pydantic AI: Build Type-Safe LLM Agents in Python](https://realpython.com/pydantic-ai/)** — Real Python shows how to use Pydantic AI to create LLM agents with static‑type safety, structured outputs, function calling, and dependency‑injection patterns. *Source: [Real Python](https://realpython.com)*  

- **[Google is doubling Gemini Flash prices — and it could cost developers an extra $67,500 a month](https://thenewstack.io/gemini-flash-price-doubles/)** — Google announced a price increase for Gemini Flash that could raise monthly expenses for heavy users by up to $67,500. *Source: [The New Stack](https://thenewstack.io)*  

- **[Qubes virtio-gpu Technical Preview](https://forum.qubes-os.org/t/qubes-virtio-gpu-technical-preview/44790)** — The Qubes OS community released a technical preview of virtio‑GPU support, aiming to improve graphical performance for virtual machines. *Source: [Lobsters](https://lobste.rs)*  

- **[Anthropic Admits Sharing Claude Chat Titles With Fraud Detection Firm for 2.5 Years](https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html)** — Anthropic confirmed that it unintentionally transmitted Claude chat, project, and artifact titles to Sift for fraud detection over a 2½‑year period. *Source: [The Hacker News](https://thehackernews.com)*  

- **[Why Developer Meetups Still Matter in the Age of AI](https://freek.dev/3266-why-developer-meetups-still-matter-in-the-age-of-ai)** — Elian Van Cutsem argues that in‑person meetups foster spontaneous knowledge exchange and community bonds that AI‑driven answers can’t replicate. *Source: [Freek.dev](https://freek.dev)*  

- **[Meet the new tech laws of 2027](https://www.theverge.com/policy/1062472/state-tech-ai-laws-2027)** — A roundup of 2027 state legislation that restricts AI‑generated content, addresses online mental‑health risks, and targets rising energy‑use concerns. *Source: [The Verge](https://www.theverge.com)*  

- **[Best of 2026: The Outage](https://thedailywtf.com/articles/best-of-2026-the-outage)** — The Daily WTF reflects on the massive 2026 service outage that disrupted many companies, warning readers to prepare for similar incidents in 2027. *Source: [The Daily WTF](https://thedailywtf.com)*  

- **[Foxit Confirms Admin Console Breach, Urges Microsoft Entra Users to Revoke App Secrets](https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html)** — Foxit disclosed a coordinated attack on its Admin Console and advised Microsoft Entra customers to revoke any associated app secrets. *Source: [The Hacker News](https://thehackernews.com)*  

- **[CISA Orders Federal Agencies to Patch HaloPSA by January 3 Amid Active Exploitation](https://thehackernews.com/2027/01/cisa-orders-federal-agencies-to-patch.html)** — CISA warned that threat actors are actively exploiting an unpatched vulnerability in HaloPSA and mandated remediation by Jan 3. *Source: [The Hacker News](https://thehackernews.com)*  

- **[Zapier Breach Exposes Customer Records and May Have Compromised API Keys and Access Tokens](https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html)** — Zapier reported a breach that leaked customer data and potentially exposed API keys and access tokens used in automated workflows. *Source: [The Hacker News](https://thehackernews.com)*  

- **[Python 3.14: Lazy Annotations](https://realpython.com/python-annotations/)** — Real Python explains Python 3.14’s lazy‑evaluation of type annotations, which improves import speed and resolves longstanding hinting issues. *Source: [Real Python](https://realpython.com)*  

- **[Build a Tic-Tac-Toe Game Engine With an AI Player in Python](https://realpython.com/tic-tac-toe-ai-python/)** — A step‑by‑step tutorial shows how to implement a Tic‑Tac‑Toe engine and an unbeatable AI opponent using the minimax algorithm. *Source: [Real Python](https://realpython.com)*  

- **[SpaceX's New Grok 5 Model Takes On Anthropic and OpenAI](https://realpython.com/ai-news-weekly-2027-01-01/)** — Real Python’s AI news roundup highlights SpaceX’s Grok 5 model, positioning it as a competitive alternative to Anthropic and OpenAI offerings. *Source: [Real Python](https://realpython.com)*  

- **[PySimpleGUI: The Simple Way to Create a GUI With Python](https://realpython.com/pysimplegui-python/)** — The article demonstrates building cross‑platform GUIs with PySimpleGUI, including image viewers, Matplotlib plots, and OpenCV filters. *Source: [Real Python](https://realpython.com)*  

- **[GitHub Copilot: Fly With Python at the Speed of Thought](https://realpython.com/github-copilot-python/)** — Real Python walks through using GitHub Copilot for Python code completion, test generation, and library discovery directly in the editor. *Source: [Real Python](https://realpython.com)*  

- **[Quiz: Three Ways of Storing and Accessing Lots of Images in Python](https://realpython.com/quizzes/storing-images-in-python/)** — A short quiz tests knowledge of image storage options in Python, comparing PNG files, LMDB, and HDF5 for speed and disk usage. *Source: [Real Python](https://realpython.com)*  

- **[Why Is It Important to Close Files in Python?](https://realpython.com/why-close-file-python/)** — The guide explains that failing to close files can exhaust OS file handles, risk data loss on crashes, and cause resource leaks. *Source: [Real Python](https://realpython.com)*  

- **[What Are Python Wheels and Why Should You Care?](https://realpython.com/python-wheels/)** — Wheels are binary distribution packages that speed up installation and improve reliability; the article also shows how to build custom wheels. *Source: [Real Python](https://realpython.com)*  

- **[Python for Data Analysis: A Practical Guide](https://realpython.com/python-for-data-analysis/)** — Readers learn a complete data‑analysis workflow with pandas, Matplotlib, and scikit‑learn, from data loading to model evaluation. *Source: [Real Python](https://realpython.com)*  

- **[What Are Mixin Classes in Python?](https://realpython.com/python-mixin/)** — The piece introduces mixin classes as a pattern for composing reusable functionality without deep inheritance hierarchies. *Source: [Real Python](https://realpython.com)*  

- **[Quiz: Python Annotations](https://realpython.com/quizzes/python-annotations/)** — This quiz checks understanding of type annotations, covering differences between runtime evaluation in various Python versions. *Source: [Real Python](https://realpython.com)*  

- **[Grok 5 and River-1-Base](https://simonwillison.net/2026/Dec/31/grok-5-river-1/)** — Simon Willison reports that SpaceX’s Super Intelligence team released the Grok 5 and River‑1‑Base models on the last day of 2026. *Source: [Simon Willison](https://simonwillison.net)*  

- **[Thunderbolt: a runtime for the Bolt scripting language](https://drewdevault.com/blog/Thunderbolt-runtime/)** — Drew DeVault announces Thunderbolt, a new runtime designed to execute scripts written in the Bolt language. *Source: [Drew DeVault](https://drewdevault.com)*  

- **[Agents Don’t Hallucinate](https://lucumr.pocoo.org/2027/1/1/agents-dont-hallucinate/)** — Armin Ronacher argues that properly designed AI agents can avoid hallucinations by grounding outputs in reliable data sources. *Source: [Armin Ronacher](https://lucumr.pocoo.org)*  

- **[The government squeezes in one more startup stake before 2027