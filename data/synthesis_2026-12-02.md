---
HEADLINE: Faster agents put engineering controls in focus

Wednesday’s briefing connects faster software production with the infrastructure, diagnostics, and controls needed to make it useful. Alongside new agent-oriented platforms, the reporting highlights practical constraints: resource contention, privileged CI execution, data movement, and the gap between generating code and shipping reliable software.

## 🧑‍💻 Software Engineering

### [Build a dividend stock screener in Python](https://dev.to/louis_terrell_dev/build-a-dividend-stock-screener-in-python-1g4i)
*A small financial-data application illustrates how much useful filtering can fit into a straightforward API workflow.*

The tutorial builds a dividend screener in about 50 lines of Python, retrieving 20 stocks in one request through Yahoo Finance Turbo. It retains stocks with dividend yields of at least 2.5% and payout ratios no higher than 80%, then prints yield, payout ratio, P/E, price, and ex-dividend date. The stated prerequisites are Python 3.8 or later, the `requests` package, and a free RapidAPI key.

The engineering value is the separation between data retrieval and explicit selection rules: the program makes its criteria visible rather than burying them in a spreadsheet. Those criteria remain a screen, not an assessment of investment quality. The supplied excerpt does not establish data freshness, missing-field handling, or API limits, so the compact example should not be mistaken for a production financial-data pipeline—or investment advice.

*Sources: [Dev.to](https://dev.to/louis_terrell_dev/build-a-dividend-stock-screener-in-python-1g4i)*

### [ty 1.0](https://simonwillison.net/2026/Dec/1/ty/)
*A production recommendation brings Astral’s Python type checker into sharper consideration for large codebases.*

Simon Willison highlights the 1.0 release of Astral’s `ty`, which its maintainers now recommend for production use. The announcement quoted in his post says it is OpenAI’s default and most widely deployed type checker, covering many millions of lines of critical Python. It reports a median 24-fold speedup and a 73% reduction in peak memory usage from OpenAI’s internal migration.

Those figures make a strong case for evaluating the cost of type checking, particularly where feedback time constrains developer workflows. They are results from one organization’s migration, however, not a guarantee for other repositories. The post also notes built-in Django support when `django-types` is installed: framework compatibility remains part of an adoption decision, alongside performance and the production-readiness milestone.

*Sources: [Simon Willison](https://simonwillison.net/2026/Dec/1/ty/), [Astral](https://astral.sh/blog/ty-1.0)*

### [Large CSV imports in Datasette (Datasette Advent Day 1)](https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/)
*Browser-side streaming expands Datasette’s upload workflow without treating an entire file as one import payload.*

Datasette 1.0a46 adds browser uploads for large CSV and TSV files. According to project creator Simon Willison, the browser streams and parses the files, then sends records to Datasette’s insert API in batches. His accompanying demonstration imports 26,000 rows of iNaturalist observations and opens a December series explaining features across Datasette and its plugin ecosystem.

The meaningful architectural change is incremental ingestion: parsing and submission proceed in pieces rather than requiring a single monolithic upload-and-import operation. Willison describes support for files “of any size,” but the supplied material does not quantify throughput or establish practical browser, server, or deployment limits. The feature is therefore best understood as removing a particular workflow constraint, not proving unlimited capacity.

*Sources: [Simon Willison](https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/)*

### [AI agents write code faster than humans ever could. So why does it still take so long to ship?](https://thenewstack.io/engineers-become-process-engineers/)
*An argument about delivery bottlenecks challenges teams to distinguish code production from completed engineering work.*

The New Stack frames a growing tension: if agents accelerate code generation, why does shipping still take so long? Its supplied opening argues that software processes historically assumed people capable of writing code were the scarce resource. That framing asks whether existing organizational processes still match the work when code production becomes faster.

The useful implication is a measurement question, not a demonstrated productivity result: teams should distinguish time spent producing code from time spent getting a change ready for users. Faster generation alone cannot establish faster delivery. The excerpt supplies neither comparative measurements nor the article’s full proposed remedies, so it supports examining where work waits—not declaring that a particular organizational redesign has been proven.

*Sources: [The New Stack](https://thenewstack.io/engineers-become-process-engineers/)*

### [Engineering a Parametric CNC Shaker Cabinet Door DXF Engine: 90 V-Bit Sharp Corners, Mirrored 35mm Blum/Salice/Hettich Hinges](https://dev.to/cutpathcad/engineering-a-parametric-cnc-shaker-cabinet-door-dxf-engine-90deg-v-bit-sharp-corners-mirrored-35mm-2h6o)
*Manufacturing-oriented software exposes the consequences of getting geometry and coordinate transformations wrong.*

This CNC design article focuses on three failure modes in one-piece MDF Shaker cabinet doors: rounded internal corners after pocket clearing, incorrectly mirrored hinge locations on the back face, and hinge-cup geometry that conflicts with material thickness or the recessed panel. Its examples connect nominal dimensions to physical constraints, including the radius left by a 12.7 mm clearing endmill.

For software engineers, the broader lesson is that parametric output needs to encode manufacturing relationships, not merely draw plausible shapes. A back-face operation changes the relevant orientation, while a valid-looking bore can still conflict with surrounding geometry. The supplied excerpt identifies those constraints but does not expose the complete DXF engine or its verification, so it cannot establish that the implementation handles every configuration correctly.

*Sources: [Dev.to](https://dev.to/cutpathcad/engineering-a-parametric-cnc-shaker-cabinet-door-dxf-engine-90deg-v-bit-sharp-corners-mirrored-35mm-2h6o)*

### [Why ThingsCode Uses Code Actions Instead of Forms](https://dev.to/joente/why-thingscode-uses-code-actions-instead-of-forms-52e1)
*ThingsCode favors editable database operations over a separate form-driven interface for every management task.*

ThingsCode, a web IDE and studio for ThingsDB, describes a common Code Action Modal for almost every schema, user, backup, procedure, and module operation. Rather than translating each action into a dedicated collection of fields and controls, the interface opens a focused editor containing prefilled ThingsDB code that users can inspect, modify, and execute.

The design makes the underlying operation visible and preserves the flexibility of a programmable database. Its corresponding trade-off is that users must engage with the query language instead of relying exclusively on constrained forms. The supplied material explains the design rationale, but provides no usability study or error-rate comparison; it is an instructive interface choice rather than evidence that code-first management is universally preferable.

*Sources: [Dev.to](https://dev.to/joente/why-thingscode-uses-code-actions-instead-of-forms-52e1)*

### [How to Make a Feature Announcement Video for Your SaaS (Release Notes People Actually Watch)](https://dev.to/amer_kasem_49e31ccb43f4c9/how-to-make-a-feature-announcement-video-for-your-saas-release-notes-people-actually-watch-31g0)
*Feature communication is presented as part of delivery, with short demonstrations connecting release notes to actual interface actions.*

The guide recommends 30- to 90-second feature announcement videos that show a change on the product’s real screen. Its central example is familiar: announcing CSV export does not necessarily tell users which report supports it, where the control is, or what the output contains. A demonstration can answer those questions more directly than a terse changelog entry.

The practical implication is that shipping a capability and making it discoverable are separate tasks. Showing the action in context may help bridge that gap, especially inside the application where users encounter the workflow. The excerpt’s broad claims about unread changelogs and video effectiveness are not accompanied by measurements, however; teams should treat the format as a communication technique to evaluate, not a guaranteed adoption fix.

*Sources: [Dev.to](https://dev.to/amer_kasem_49e31ccb43f4c9/how-to-make-a-feature-announcement-video-for-your-saas-release-notes-people-actually-watch-31g0)*

## Cloud

### [Vercel CI now supports public GitHub repositories](https://vercel.com/changelog/vercel-ci-now-supports-public-github-repositories)
*Public-repository support extends Vercel’s CI workflow while making fork execution an explicit permission boundary.*

Vercel CI now supports public GitHub repositories with the same setup and task configuration used for private repositories. Tasks are selected through the `ci` tag in `turbo.json`. On each push, the service runs affected, uncached tagged tasks and their required dependencies, reusing cached results and skipping unaffected work.

The important qualification concerns pull requests from forks: they do not run automatically because their code would execute with the repository’s CI permissions. Instead, the check links to an approval page in Vercel’s dashboard, and a team member must approve each attempt. That preserves a deliberate review point for untrusted contributions, at the cost of additional maintainer involvement in public contribution workflows.

*Sources: [Vercel](https://vercel.com/changelog/vercel-ci-now-supports-public-github-repositories)*

### [Streamlined domain setup and overview page](https://vercel.com/changelog/new-domain-pages-for-setup-traffic-and-dns)
*Vercel brings domain onboarding and a short operational view into the same dashboard entry point.*

Adding a domain in Vercel now opens an Overview page that guides configuration. Users can connect the domain to a project or configure Vercel DNS, with the page displaying the records or nameservers to enter at their provider. Once configured, it shows requests, error rate, and latency over the preceding 12 hours, together with domain details and connected projects.

The change connects two stages that are often treated separately: establishing a domain’s configuration and checking what it is doing afterward. Separate tabs now hold DNS records, certificates, and nameservers. This is a navigation and visibility improvement; the announcement does not describe new alerting, longer-term analytics, or changes to DNS behavior, so the 12-hour overview should not be read as a replacement for broader monitoring.

*Sources: [Vercel](https://vercel.com/changelog/new-domain-pages-for-setup-traffic-and-dns)*

### [AWS is rebuilding its analytics stack for AI agents. DuckDB is at the center of it.](https://thenewstack.io/aws-duckdb-athena-redshift-emr/)
*AWS’s reported analytics overhaul positions data infrastructure as part of the agent platform, not merely a downstream reporting system.*

The New Stack reports that AWS has announced a major overhaul of its analytics portfolio, framing the changes around the rise of AI agents and placing DuckDB at the center of its account. The supplied opening establishes the strategic direction, but stops before explaining the individual service changes or DuckDB’s precise integration.

That distinction matters for engineering decisions. An agent-oriented analytics strategy raises questions about how software accesses and processes data, but the excerpt does not establish execution paths, compatibility, availability, pricing, or migration requirements. The report signals an architectural development worth evaluating; it does not, on the supplied evidence, justify assuming existing analytics workloads must move or that a specific replacement is ready.

*Sources: [The New Stack](https://thenewstack.io/aws-duckdb-athena-redshift-emr/)*

## 🔧 DevOps & SRE

### [Get started with Zapier](https://zapier.com/blog/get-started-with-zapier)
*Zapier presents automation building as accessible from either its own interface or an AI assistant.*

Zapier’s introductory guide describes workflows that run automatically across applications and says users can begin building either inside Zapier or from assistants such as Claude and ChatGPT. It promises an introduction to a first Zap, team use cases, and how the platform keeps automations running after they are built.

The notable framing is that the assistant becomes another starting point for configuring automation, rather than replacing the automation platform itself. Operational evaluation still needs to address what runs and how it is maintained. Although the introduction claims enterprise-grade security and ongoing reliability support, the supplied excerpt contains no specific controls, recovery behavior, or service commitments against which to assess those claims.

*Sources: [Zapier](https://zapier.com/blog/get-started-with-zapier)*

### [Beyond CPU Utilization: Using PSI to Diagnose Kubernetes Resource Contention](https://kubernetes.io/blog/2026/12/01/using-psi-to-diagnose-kubernetes-resource-contention/)
*Pressure Stall Information distinguishes busy processors from workloads waiting for an opportunity to run.*

The Kubernetes post explains why CPU utilization alone can obscure contention in latency-sensitive AI inference services. Two tasks running on two CPUs and six tasks competing for the same CPUs can produce similar utilization while experiencing different amounts of waiting. Linux Pressure Stall Information measures that waiting, and Kubernetes exposes PSI through the kubelet, with the metrics stable from version 1.36.

The author describes testing the same workload in two configurations on a node restricted to two CPUs; both showed 2001m of CPU usage in `kubectl top`. The supplied excerpt ends before the complete results, so it does not support a numerical conclusion about the latency difference. The diagnostic lesson is nevertheless clear: utilization describes activity, while pressure adds evidence about contention that activity alone cannot reveal.

*Sources: [Kubernetes Blog](https://kubernetes.io/blog/2026/12/01/using-psi-to-diagnose-kubernetes-resource-contention/)*

### [Enterprise Live Migrations is now generally available](https://devblogs.microsoft.com/devops/elm/)
*Microsoft’s migration offering targets the operational disruption involved in moving repositories between development platforms.*

Microsoft announces general availability of Azure DevOps Enterprise Live Migrations, describing it as a way to move Azure DevOps repositories to GitHub Enterprise Cloud with data residency while minimizing disruption. The announcement situates the offering within its longer-running encouragement for Azure Repos customers to move to GitHub for AI-powered and agentic development capabilities.

For platform teams, the meaningful development is the availability of a migration option explicitly framed around continuity and the stated data-residency destination. “Minimizing disruption” is not a promise of zero downtime or complete migration fidelity. The excerpt does not specify supported artifacts, synchronization behavior, eligibility, or cutover requirements, all of which remain material to an actual migration plan.

*Sources: [Azure DevOps Blog](https://devblogs.microsoft.com/devops/elm/)*

## Security

### [Risky Business #862 -- I love the smell of ARTEX in the morning](https://risky.biz/RB862/)
*The episode pairs discussion of agentic threats with research showing why apparently limited injection flaws deserve careful assessment.*

Patrick Gray and James Wilson are joined by former DARPA official and defence technology startup CEO Perri Adams for a cybersecurity news discussion. The episode description lists topics including agentic attacks, Salt Typhoon, Anthropic’s cryptography papers, and Amazon’s open-weight Ergo model. These are advertised discussion subjects, not detailed incident evidence in the supplied material.

A more concrete technical thread comes from the PortSwigger-sponsored segment: researcher Tom Stacey discusses work with James Kettle that escalated apparently low-risk HTTP header injections into more serious issues. The description also attributes their prevalence partly to a common nginx misconfiguration. Without the configuration or exploit details, defenders cannot derive a specific fix here, but the research challenges assessments that consider a header-injection primitive only in isolation.

*Sources: [Risky Business](https://risky.biz/RB862/)*

### [Microsoft Details AI-Assisted ISP Attack That Compromised Three Peer Servers in 13 Minutes](https://thehackernews.com/2026/12/microsoft-details-ai-assisted-isp.html)
*A reported intrusion illustrates the distinction between novel attack techniques and faster, adaptive execution of familiar ones.*

The Hacker News reports Microsoft’s disclosure of an intrusion at an unnamed internet service provider involving CyberStrikeAI, described as an AI-native security testing platform. According to the supplied account, the operation placed PHP shells on three peer servers within 13 minutes and repeatedly adjusted credentials, tools, and routes. Microsoft characterized the underlying techniques as largely familiar.

The operational concern is therefore not necessarily a new exploit class, but the pace and adaptability with which an attacker can apply known methods. That can make detection and containment timing especially consequential. The excerpt does not establish the initial entry point, the extent of human direction, or a full incident timeline, so it should not be treated as proof that the attack was autonomous or that AI alone explains its speed.

*Sources: [The Hacker News](https://thehackernews.com/2026/12/microsoft-details-ai-assisted-isp.html)*

## AI/ML

### [NVIDIA Aerial Sense: Unlocking High-Fidelity Sensing in Cellular Networks](https://developer.nvidia.com/blog/nvidia-aerial-sense-unlocking-high-fidelity-sensing-in-cellular-networks/)
*Cellular radio signals are presented as a sensing resource as well as a communications medium.*

NVIDIA’s Aerial Sense article begins with a physical observation: signals exchanged between cellular networks and devices also reflect from vehicles, buildings, and moving objects. It introduces integrated sensing in that context, while the supplied illustration depicts a moving robot alongside a position plot. The article’s framing is that communications infrastructure can also provide information about its surroundings.

For developers, the interesting direction is the connection between radio infrastructure and applications that need environmental observations. The supplied excerpt does not establish sensing accuracy, operating range, deployment requirements, or how the illustrated result was produced. “High-fidelity” is part of NVIDIA’s positioning here; the available material is insufficient to evaluate that claim or infer readiness for a particular operational setting.

*Sources: [NVIDIA Developer Blog](https://developer.nvidia.com/blog/nvidia-aerial-sense-unlocking-high-fidelity-sensing-in-cellular-networks/)*

### [Claude Opus 4.6](https://www.anthropic.com/news/claude-opus-4-6)
*Anthropic positions an Opus upgrade across several tool-using workloads, but the supplied announcement offers little evaluation detail.*

Anthropic describes Claude Opus 4.6 as an upgrade to its smartest model and claims industry-leading performance across agentic coding, computer use, tool use, search, and finance. That breadth positions the model for workflows involving interaction and execution, rather than only generating standalone text responses.

The distinction for adopters is between the scope of the vendor’s claim and the evidence available here. The supplied material contains no benchmark methodology, pricing, latency figures, availability details, or measured comparison with another model. It supports identifying the intended workloads, but not independently ranking the release or concluding that it will improve a particular production workflow.

*Sources: [Anthropic](https://www.anthropic.com/news/claude-opus-4-6)*

### [Cloudflare Open-Sources Its Kitesurf Browser Engine for AI Agents](https://www.infoq.com/news/2026/12/cloudflare-kitesurf-open-source/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)
*An open-source browser engine gives agent builders another execution option, with deployment access control left as an explicit concern.*

InfoQ reports that Cloudflare has published Kitesurf on GitHub under Apache 2.0, three months after promising to do so. The Rust-and-WebAssembly browser engine targets AI agents, speaks the Chrome DevTools Protocol, runs locally with Wrangler, and can deploy to a Workers Paid plan. Protocol support provides a concrete interface for evaluating it alongside existing browser automation approaches, without establishing complete compatibility.

The report also says Kitesurf has no authentication of its own, making access control a deployment responsibility that cannot simply be assumed away. Separately, questions from Reddit users about whether Cloudflare’s browser can pass bot detection remain questions, not demonstrated capabilities. Open-source availability enables inspection and experimentation; it does not establish that the engine bypasses anti-bot systems or is ready for unrestricted exposure.

*Sources: [InfoQ](https://www.infoq.com/news/2026/12/cloudflare-kitesurf-open-source/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

### [Specialized pronunciation requires supported controls and listening tests](https://dev.to/yuan000/specialized-pronunciation-requires-supported-controls-and-listening-tests-k32)
*Speech-generation quality depends on controllable pronunciation and contextual evaluation, not just a convincing demonstration.*

The article recommends testing pronunciation controls from providers including MiniMax, Cartesia, Fish Audio, Mistral, and cloud speech services. It distinguishes changing spoken text—such as expanding an abbreviation—from controlling its phonetic realization through dictionaries or phoneme mechanisms. When reproducibility matters, it recommends explicit controls rather than relying on a one-off instruction about speaking style.

Its strongest practical point is that correctness must survive context: a product name may work alone but fail in a sentence, and an acronym may be rendered inconsistently across paragraphs. Specialist acceptance can also differ from general intelligibility. The excerpt does not provide a complete provider capability matrix, so it supports listening tests using the intended voice and material, not assuming every listed service supports equivalent controls.

*Sources: [Dev.to](https://dev.to/yuan000/specialized-pronunciation-requires-supported-controls-and-listening-tests-k32)*

### [How to Animate a Photo With AI: Seedance 2.0](https://dev.to/refvio/how-to-animate-a-photo-with-ai-seedance-20-5f60)
*A single-image video example highlights both motion prompting and the limits of preserving visual identity.*

The tutorial describes generating a video whose first frame matches a supplied image, then synthesizing motion around it. Its example uses Seedance 2.0 through REFVIO to produce a 10-second clip from one image and one prompt. The source frame and resulting clip depict a fictional generated character, not footage of a real person.

The author identifies source-image clarity and precise motion instructions as important inputs, warning that requests for too many simultaneous actions can make the face drift from the original. This makes the example useful as a bounded creative workflow, not evidence of reliable identity preservation across arbitrary sequences. The guide also explicitly calls for rights to the source image, including permission when using another person’s photograph.

*Sources: [Dev.to](https://dev.to/refvio/how-to-animate-a-photo-with-ai-seedance-20-5f60)*

## Quick Reads

---

- **[Use the Asterisk Wildcard in Excel Find and Replace](https://dev.to/hodadak_official/use-the-asterisk-wildcard-in-excel-find-and-replace-4910)** — This tutorial explains how Excel’s asterisk wildcard can help standardize variations of client names through Find and Replace. *Source: [Dev.to (Top)](https://dev.to/hodadak_official/use-the-asterisk-wildcard-in-excel-find-and-replace-4910)*

- **[Solved exercise: threads that split a calculation in Python](https://dev.to/kernel_dev/solved-exercise-threads-that-split-a-calculation-in-python-51fe)** — A worked Python exercise demonstrates splitting a calculation across threads. *Source: [Dev.to (Top)](https://dev.to/kernel_dev/solved-exercise-threads-that-split-a-calculation-in-python-51fe)*

- **[Atomic CSS in dx-styles: a build option, and when to use it](https://dev.to/anber/atomic-css-in-dx-styles-a-build-option-and-when-to-use-it-2b31)** — The article examines dx-styles’ atomic CSS build option, introduced as a second output model in version 1.6, and rendering-cost improvements in version 1.7. *Source: [Dev.to (Top)](https://dev.to/anber/atomic-css-in-dx-styles-a-build-option-and-when-to-use-it-2b31)*

- **[Start API Troubleshooting with a Minimal Reproducible Request](https://dev.to/yuan000/start-api-troubleshooting-with-a-minimal-reproducible-request-5bk9)** — This troubleshooting guide recommends shrinking a failing request while preserving its endpoint, authentication method, and model family. *Source: [Dev.to (Top)](https://dev.to/yuan000/start-api-troubleshooting-with-a-minimal-reproducible-request-5bk9)*

- **[Context is the new schema: Why shared meaning is an engineering problem now.](https://thenewstack.io/context-is-new-schema/)** — The article argues that managing context and shared meaning has become an engineering concern. *Source: [The New Stack](https://thenewstack.io/context-is-new-schema/)*

- **[New TZRat Android Malware Silently Hijacks Phones and Streams Victims' Screens](https://thehackernews.com/2026/12/new-tzrat-android-malware-silently.html)** — Researchers have disclosed TZRat, an Android malware family reportedly capable of controlling infected devices and streaming their screens. *Source: [The Hacker News](https://thehackernews.com/2026/12/new-tzrat-android-malware-silently.html)*

- **[AWS Strands Team Open Sources Factory Agents for Autonomously Driven Engineering Work](https://www.infoq.com/news/2026/12/aws-strands-rust-preview/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)** — InfoQ reports that AWS’s Strands team has open-sourced Strands Factory, a reference architecture for autonomously driven engineering work. *Source: [InfoQ](https://www.infoq.com/news/2026/12/aws-strands-rust-preview/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

- **[Moving up the value chain: How Docusign’s CTO measures AI impact and builds for deprecation](https://stackoverflow.blog/2026/12/02/how-docusign-s-cto-measures-ai-impact/)** — Docusign CTO Sagnik Nandy joins Stack Overflow’s Peter O’Connor to discuss measuring AI’s impact and building for deprecation. *Source: [Stack Overflow Blog](https://stackoverflow.blog/2026/12/02/how-docusign-s-cto-measures-ai-impact/)*

- **[Jensen Huang’s congressional gauntlet is just getting started](https://www.theverge.com/policy/1048479/nvidia-ceo-jensen-huang-capitol-hill)** — The Verge covers Nvidia CEO Jensen Huang’s turbulent start to a week on Capitol Hill. *Source: [The Verge - Tech](https://www.theverge.com/policy/1048479/nvidia-ceo-jensen-huang-capitol-hill)*

- **[Introducing Sonnet 4.6](https://www.anthropic.com/news/claude-sonnet-4-6)** — Anthropic describes Claude Sonnet 4.6 as an upgrade across coding, computer use, long reasoning, agent planning, knowledge work, and design. *Source: [Anthropic Blog](https://www.anthropic.com/news/claude-sonnet-4-6)*

- **[“There is no scalable way to find them all”: AWS Continuum wants to illuminate agent security blind spots](https://thenewstack.io/aws-continuum-agent-security-blindspots/)** — The New Stack examines AWS Continuum’s effort to address security blind spots associated with AI agents. *Source: [The New Stack](https://thenewstack.io/aws-continuum-agent-security-blindspots/)*

- **[Google tried to wall off its coding agent, Antigravity. Developers had other plans.](https://thenewstack.io/google-antigravity-orchestration-terms/)** — The article examines tensions between Google’s restrictions on its Antigravity coding agent and developers’ intended uses. *Source: [The New Stack](https://thenewstack.io/google-antigravity-orchestration-terms/)*

- **[SpaceX folds Cursor into Grok Build, touting speed and model choice. Where OpenAI fits remains unclear.](https://thenewstack.io/spacex-cursor-grok-build/)** — The New Stack reports that SpaceX is integrating Cursor into Grok Build, emphasizing speed and model choice while OpenAI’s role remains unclear. *Source: [The New Stack](https://thenewstack.io/spacex-cursor-grok-build/)*

- **[GitHub now has 1.4 million AGENTS.md files — and AI agents are rewriting their own rules](https://thenewstack.io/agents-md-instruction-files/)** — The New Stack reports that GitHub hosts 1.4 million AGENTS.md files and examines AI agents modifying their own instructions. *Source: [The New Stack](https://thenewstack.io/agents-md-instruction-files/)*

- **[Bridging the hybrid gap: How Broadcom and Kubernetes are tackling workload portability](https://thenewstack.io/kubernetes-workload-portability-vmware/)** — This podcast episode, recorded at KubeCon + CloudNativeCon in Salt Lake City, explores Broadcom and Kubernetes approaches to workload portability in hybrid environments. *Source: [The New Stack](https://thenewstack.io/kubernetes-workload-portability-vmware/)*

- **[Amazon releases its first open-weight model, Ergo, to protect enterprise ‘exhaust’](https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/)** — TechCrunch reports that Amazon has released Ergo, its first internally developed open-weight AI model, positioning it around enterprise data protection. *Source: [TechCrunch](https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/)*

- **[Presentation: AI First, Quality Always: Agentic SDLC Adoption Case Study](https://www.infoq.com/presentations/red-hat-agentic-ai-sdlc/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)** — This presentation offers a case study on adopting agentic AI in the software development lifecycle while maintaining a focus on quality. *Source: [InfoQ](https://www.infoq.com/presentations/red-hat-agentic-ai-sdlc/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

- **[A Three-Point Plan for AI Regulation](https://www.schneier.com/blog/archives/2026/12/a-three-point-plan-for-ai-regulation.html)** — This essay, co-written with Nathan E. Sanders and originally published in The Guardian, proposes a three-point approach to AI regulation. *Source: [Schneier on Security](https://www.schneier.com/blog/archives/2026/12/a-three-point-plan-for-ai-regulation.html)*

- **[QCon San Francisco 2026: Kent Beck on Features With Futures](https://www.infoq.com/news/2026/12/qcon-sf-kent-beck-features/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)** — InfoQ covers Kent Beck’s “Features With Futures” talk at QCon San Francisco 2026. *Source: [InfoQ](https://www.infoq.com/news/2026/12/qcon-sf-kent-beck-features/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

- **[Use Merged Pull Requests To Guide AI Reviews](https://glebbahmutov.com/blog/use-merged-pull-requests/)** — Gleb Bahmutov recommends using merged pull requests to guide AI code reviews alongside maintained review instructions. *Source: [Gleb Bahmutov](https://glebbahmutov.com/blog/use-merged-pull-requests/)*

- **[API Security Weaknesses Trigger Massive Welfare Fraud in South Africa](https://www.darkreading.com/cyberattacks-data-breaches/api-security-weaknesses-massive-welfare-fraud-south-africa)** — Dark Reading reports that fraudsters exploited an insecure application process to claim nearly half of the accounts for young adults in one South African social security program. *Source: [Dark Reading](https://www.darkreading.com/cyberattacks-data-breaches/api-security-weaknesses-massive-welfare-fraud-south-africa)*

- **[Claude 5-minute prompt cache vs GPT 30-minute cache: the cost of pauses](https://www.requesty.ai/blog/claude-5-minute-prompt-cache)** — The article compares Claude’s five-minute prompt cache with GPT’s 30-minute cache, focusing on the cost implications of pauses between requests. *Source: [Hacker News (Best)](https://www.requesty.ai/blog/claude-5-minute-prompt-cache)*

- **[You can now use Claude by talking to your Apple Watch](https://techcrunch.com/2026/12/01/you-can-now-use-claude-by-talking-to-your-apple-watch/)** — A new dedicated Claude app for Apple Watch lets users interact with the chatbot through voice commands, TechCrunch reports. *Source: [TechCrunch](https://techcrunch.com/2026/12/01/you-can-now-use-claude-by-talking-to-your-apple-watch/)*

- **[AI can find open-source vulnerabilities. Fixing them is another matter.](https://thenewstack.io/broadcom-ai-vulnerability-remediation/)** — The article examines the gap between using AI to identify open-source vulnerabilities and getting those vulnerabilities fixed. *Source: [The New Stack](https://thenewstack.io/broadcom-ai-vulnerability-remediation/)*

- **[Deployment throughput shows where AI coding gains stall](https://thenewstack.io/deployment-throughput-shows-where-ai-coding-gains-stall/)** — The article uses deployment throughput to examine where AI-assisted coding gains stop translating into software delivery improvements. *Source: [The New Stack](https://thenewstack.io/deployment-throughput-shows-where-ai-coding-gains-stall/)*

- **[Runpod can now manage the GPUs you already own](https://thenewstack.io/runpod-hybrid-cloud-gpus/)** — The New Stack reports that Runpod can now manage customers’ existing GPUs. *Source: [The New Stack](https://thenewstack.io/runpod-hybrid-cloud-gpus/)*

- **[My team kept hiring for a year. We didn’t hire a single junior engineer.](https://thenewstack.io/ai-agents-junior-engineers/)** — The author recounts a year of continued team hiring without recruiting a single junior engineer. *Source: [The New Stack](https://thenewstack.io/ai-agents-junior-engineers/)*

- **[Optimizely Supply-Chain Attack Delivers Malware Through Websites of Major Global Brands](https://www.infoq.com/news/2026/12/optimizely-malware-attack/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)** — InfoQ reports on an Optimizely supply-chain attack that delivered malware through major global brands’ websites. *Source: [InfoQ](https://www.infoq.com/news/2026/12/optimizely-malware-attack/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

- **[Claude for Life Sciences](https://www.anthropic.com/news/claude-for-life-sciences)** — Anthropic introduces new scientific connectors and skills for Claude, alongside claimed performance improvements for life sciences research, including drug discovery. *Source: [Anthropic Blog](https://www.anthropic.com/news/claude-for-life-sciences)*

- **[Introducing the Anthropic Cyber Mission](https://www.anthropic.com/news/anthropic-cyber-mission)** — Anthropic introduces an initiative called the Anthropic Cyber Mission. *Source: [Anthropic Blog](https://www.anthropic.com/news/anthropic-cyber-mission)*