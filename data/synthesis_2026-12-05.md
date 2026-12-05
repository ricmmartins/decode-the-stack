---
HEADLINE: Automation expands; operational control becomes the test

This Saturday’s briefing connects agentic automation with the infrastructure needed to keep it predictable: scheduling, persistent state, governed inference, and security maintenance. The supplied reporting also highlights practical development bottlenecks, from large-repository builds to HTTP caching; vendor claims and incomplete excerpts require more caution than independently demonstrated results.

## 🧑‍💻 Software Engineering

### [48 Claude Code Automations That Run My Business While I Sleep](https://dev.to/hisashispace/48-claude-code-automations-that-run-my-business-while-i-sleep-514o)
*The useful shift is from interactive AI assistance to scheduled work, but the productivity claim remains personal rather than benchmarked.*

The author describes 48 automated jobs, including a 2 a.m. backup, support-email reply drafts, and a morning report, without leaving a chat window open overnight. These examples distinguish several kinds of work: routine maintenance, preparation for human communication, and information delivery. The reported feeling of nearly 100-fold productivity is an individual assessment, not evidence that comparable businesses would achieve that improvement.

For software teams, the important question is how an AI-assisted workflow becomes an operational service rather than a recurring conversation. The article promises a schedule file, a job inventory, five safeguards, and an account of what was not tested, but those details are absent from the supplied excerpt. Consequently, neither its failure handling nor its suitability for unattended consequential actions can be assessed here. The additional Dev.to link supplies no supporting excerpt and does not independently corroborate the automation claims.

*Sources: [Dev.to — automation account](https://dev.to/hisashispace/48-claude-code-automations-that-run-my-business-while-i-sleep-514o), [Dev.to — additional supplied link](https://dev.to/devanshu_patil/the-secret-fund-feature-started-as-a-single-user-request-heres-the-whole-story-34gn)*

### [Scraping 1688, Taobao, Xiaohongshu & Douyin Without Cookies (HTTP API, n8n & MCP)](https://dev.to/krisfang/scraping-1688-taobao-xiaohongshu-douyin-without-cookies-http-api-n8n-mcp-4dop)
*HTTP-based extraction promises less browser overhead, while leaving reliability and access-policy questions unresolved.*

The maintainers present their Apify Actors as an alternative to browser-driven extraction from Chinese commerce and social platforms. They identify mainland-phone-number login requirements, expiring cookies, verification loops, and headless-browser resource use as recurring obstacles. Their advertised implementation uses 512 MB HTTP containers without customer-supplied cookies or Chinese phone login, starting at $1.50 per 1,000 items, with tier discounts and a five-item preview.

The operational appeal is fewer browser-session dependencies and a per-item pricing model. However, the comparison with legacy Playwright costs of $5–$6 per 1,000 items comes from the service’s maintainers, not a supplied independent benchmark. The excerpt does not establish extraction completeness, sustained availability, permission to collect particular data, or the advertised n8n and MCP integration behavior. A lightweight interface should therefore be evaluated separately from its data quality and suitability for a permitted use case.

*Sources: [Dev.to](https://dev.to/krisfang/scraping-1688-taobao-xiaohongshu-douyin-without-cookies-http-api-n8n-mcp-4dop)*

### [Amazon and Zillow image URLs: what each size code returns, measured](https://dev.to/casper_tran_59c6a8b1e1f3d/amazon-and-zillow-image-urls-what-each-size-code-returns-measured-81j)
*Image URL rewriting needs site-specific measurement, not a universal assumption that bigger means better.*

The author reports testing Amazon and Zillow image-address patterns with curl in November and again on December 5. In the supplied account, removing Amazon’s size modifier returns the uploaded image. Zillow is less straightforward: it has three size-code families, its largest variant crops portrait images, and one family enlarges small originals. Those differences make dimensions an inadequate standalone measure of image fidelity.

For an extension selecting full-size images, the trade-off is between resolution, preservation of composition, and avoidance of artificial enlargement. The measurements offer a more grounded basis than guessing from URL syntax, but the excerpt omits the full results and sample coverage. These are observed platform behaviors, not supplied contractual guarantees that every image or future CDN configuration will behave identically.

*Sources: [Dev.to](https://dev.to/casper_tran_59c6a8b1e1f3d/amazon-and-zillow-image-urls-what-each-size-code-returns-measured-81j)*

### [Google Open-Sources ABFS to Accelerate Development in Large Git Repositories](https://www.infoq.com/news/2026/12/google-abfs-large-git-repos/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)
*ABFS targets checkout and build delays, addressing development throughput below the editor and coding-assistant layers.*

InfoQ reports that Google has released Another Build File Service, or ABFS, on GitHub. Originally developed to accelerate Android builds, it aims to reduce checkout and build times in large Git repositories and is being extended to work with Bazel and Chromium. The scope matters: faster code generation does not itself resolve the time required to obtain a working tree or build the resulting changes.

The open-source release gives teams a potential option to investigate for repository-scale bottlenecks. Adoption decisions nevertheless need evidence beyond the project’s objective. The supplied excerpt contains no performance measurements, implementation details, deployment requirements, or confirmation that the Bazel and Chromium extensions are complete. It supports interest in ABFS, rather than a conclusion that it will accelerate a particular existing pipeline.

*Sources: [InfoQ](https://www.infoq.com/news/2026/12/google-abfs-large-git-repos/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

### [Draw faster and score more: five habits for the drawer](https://dev.to/board_it_b11ff7d58bf863f8/draw-faster-and-score-more-five-habits-for-the-drawer-34fp)
*This game-design example shows how scoring incentives shape behavior more directly than visual polish does.*

The article recommends recognizable outlines, avoiding erasure, using hint letters, prioritizing the first successful guess, and choosing drawable words. Its supplied scoring rules explain the emphasis: on the default 100-second clock, an immediate guess earns 500 points and a last-moment guess 100. The first correct guess receives full credit, while the second receives about 56%, making recognition speed central to the strategy.

For software professionals, the relevant connection is incentive design rather than development tooling. A scoring system that privileges early recognition encourages a different player experience from one rewarding detail or broad participation. The excerpt supports that observation for this particular game, not a general claim about productivity or interface design. It also does not provide the complete word-selection rules, so that final recommendation cannot be examined in comparable detail.

*Sources: [Dev.to](https://dev.to/board_it_b11ff7d58bf863f8/draw-faster-and-score-more-five-habits-for-the-drawer-34fp)*

### [Rental or Buy: The Three Numbers That Decide It Before Price Does](https://dev.to/angel_huang_a28928d59502a/rental-or-buy-the-three-numbers-that-decide-it-before-price-does-21ac)
*The supplied hardware-procurement advice puts utilization and storage ahead of headline purchase price.*

This article concerns display walls, not software infrastructure. Its practical recommendation is to consider buying when equipment can work for more than roughly a third of the year and dry storage is available. Renting is presented as preferable when jobs move between cities, panel requirements vary between shows, or there is nowhere to keep the cabinets between bookings. The author emphasizes storage mistakes as a recurring problem in customer decisions.

The broader planning lesson is to evaluate ownership against actual operating conditions rather than price per square metre alone. Even within the article, the utilization threshold is approximate: break-even depends on rental rates, financing, and labor. Because the excerpt stops during the first detailed section, it does not supply a complete three-number calculation. Its threshold should not be repurposed as a software or cloud purchasing rule.

*Sources: [Dev.to](https://dev.to/angel_huang_a28928d59502a/rental-or-buy-the-three-numbers-that-decide-it-before-price-does-21ac)*

### [Does your server ever answer 304? Test ETag and Last-Modified revalidation in Python](https://dev.to/hanin_mp/does-your-server-ever-answer-304-test-etag-and-last-modified-revalidation-in-python-41lj)
*Cache validators are useful only when the server correctly handles their return in conditional requests.*

The article describes a dependency-free Python check that makes up to six requests to one URL. Two ordinary requests examine validator stability; conditional requests return the observed validators; negative controls submit validators that should not match. That structure tests more than the presence of `ETag` or `Last-Modified` headers: it examines whether the server’s responses reflect their intended role.

The practical payoff is avoiding retransmission of unchanged content when a crawler can retain its existing copy after a `304 Not Modified` response. Negative controls are especially important because a successful-looking conditional response alone would not establish correct behavior. The supplied excerpt does not include the script or its results, so it describes a testing approach rather than demonstrating that any particular server passes. Its linked sitemap audit is complementary context, not supplied evidence about that separate check.

*Sources: [Dev.to — revalidation check](https://dev.to/hanin_mp/does-your-server-ever-answer-304-test-etag-and-last-modified-revalidation-in-python-41lj), [Dev.to — linked sitemap audit](https://dev.to/hanin_mp/is-your-sitemap-lastmod-telling-the-truth-audit-it-against-server-headers-in-python-4jno)*

### [Best free no-code databases: Baserow vs NocoDB vs Airtable free tier](https://dev.to/kawsarlog/best-free-no-code-databases-baserow-vs-nocodb-vs-airtable-free-tier-1787)
*Free-tier comparisons need to separate record limits, database connectivity, and workflow fit.*

The supplied comparison places Airtable’s free limit at 1,000 records per base and describes Baserow’s cloud offering as unlimited databases with 3,000 rows. It presents NocoDB as connecting to an existing SQL database at no cost. These are materially different propositions: a hosted record allowance and access to an existing database do not describe the same resource or operating responsibility.

The article’s useful framing is to choose around the work being done, rather than treat all alternatives as interchangeable replacements. Its description of Airtable as having the category’s best user experience is an editorial judgment, not a supplied measurement. The excerpt also leaves the scope of Baserow’s row allowance and the fuller collaboration, hosting, and pricing comparisons unclear. “Free” therefore remains a starting point for evaluation, not a complete cost or capacity assessment.

*Sources: [Dev.to](https://dev.to/kawsarlog/best-free-no-code-databases-baserow-vs-nocodb-vs-airtable-free-tier-1787)*

## Cloud

### [Amazon Ergo 1.0 is now available in Token Pass](https://vercel.com/changelog/amazon-ergo-1-0-is-now-available-in-token-pass)
*Vercel is packaging model access as a team subscription, changing the purchasing layer rather than proving coding performance.*

Vercel says Amazon Ergo 1.0 is now a featured Token Pass model, with open weights, a one-million-token context window, tool calling, and Zero Data Retention. Token Pass is an Early Access subscription for Pro teams: $30 per team per month provides $150 in monthly AI Gateway credit. Connected coding agents and applications consume that credit at the model’s list price, with standard API keys, OIDC tokens, or Vercel sign-in accepted as credentials.

The advertised fivefold Ergo-token purchasing advantage follows from the credit allowance, not from a lower stated per-token list price or improved model efficiency. For teams already using supported agents, the attraction is a shared gateway purchasing arrangement. The excerpt does not establish coding quality, context utilization, subscription terms beyond the stated allowance, or the scope of the retention commitment. A second supplied Vercel announcement has no accompanying excerpt and adds no verified model comparison.

*Sources: [Vercel — Ergo and Token Pass](https://vercel.com/changelog/amazon-ergo-1-0-is-now-available-in-token-pass), [Vercel — additional supplied announcement](https://vercel.com/changelog/tinsel-alpha-is-now-available-in-stealth-for-free-on-ai-gateway)*

### [Vercel Drives now supports named snapshots](https://vercel.com/changelog/vercel-drives-now-supports-named-snapshots)
*Named snapshots separate a preserved drive state from the lifetime of the sandbox using it.*

Vercel’s new named snapshots are read-only copies of a Drive at creation time; subsequent writes do not alter them. Multiple sandboxes can mount the same snapshot, and a snapshot can be forked into a writable drive. This differs from the existing `drive.snapshot()` behavior, whose snapshot lasts only as long as the sandbox mounting it. Named Drive snapshots are also distinct from snapshots of a sandbox’s whole filesystem.

That separation offers a reusable starting state for workflows that need consistent data across sandbox runs. Persistence has an explicit cost: each named snapshot is billed as Drive storage for its used size until deletion, with viewing and deletion available in the dashboard. Vercel specifies CLI 68.3.0 or later and updated language packages. The supplied ARM announcement contains no excerpt, so no relationship between that feature and snapshot compatibility can be established.

*Sources: [Vercel — named snapshots](https://vercel.com/changelog/vercel-drives-now-supports-named-snapshots), [Vercel — additional supplied ARM announcement](https://vercel.com/changelog/vercel-sandbox-now-supports-arm)*

### [Cloudflare Adopts QuePaxa, a Leaderless Consensus Algorithm](https://www.infoq.com/news/2026/12/quepaxa-consensus-algorithm/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)
*QuePaxa addresses progress during leader failures, but the supplied report does not quantify production benefits.*

InfoQ reports Cloudflare’s introduction of QuePaxa, a consensus algorithm designed to make progress without depending on a stable leader. The stated contrast with traditional leader-based approaches is continuity despite leader failures, potentially reducing delays associated with election and recovery. The development concerns a specific source of distributed-system interruption rather than a blanket promise of faster operation.

For infrastructure teams, the relevant evaluation is whether avoiding stable-leader dependence improves behavior under their actual failure conditions. The excerpt provides no benchmarks, deployment scope, fault-model details, or costs in healthy operation. It therefore supports the algorithm’s reported objective and adoption headline, while leaving its practical performance and trade-offs unresolved.

*Sources: [InfoQ](https://www.infoq.com/news/2026/12/quepaxa-consensus-algorithm/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

## 🔧 DevOps & SRE

### [GitLab named a Leader in the 2026 Gartner Magic Quadrant for Application Security Testing](https://about.gitlab.com/blog/gitlab-gartner-mq-ast-2026/)
*GitLab’s reported analyst recognition strengthens its platform positioning, without substituting for technical evaluation.*

GitLab says Gartner has named it a Leader in the 2026 Magic Quadrant for Application Security Testing for the first time, evaluated on Ability to Execute and Completeness of Vision. The company also cites its Leader placement in the 2026 DevSecOps Platforms quadrant. These are reported analyst classifications; the supplied material is GitLab’s announcement, not the underlying assessment.

GitLab interprets the results as evidence for a governed foundation connecting development, security, and AI as agents produce more code. That interpretation is the vendor’s position, not a demonstrated causal explanation for Gartner’s decision. For engineering organizations, the meaningful follow-through is whether the platform’s actual testing and governance capabilities match their requirements. The excerpt supplies no detection results, comparative feature evidence, or customer outcomes to settle that question.

*Sources: [GitLab — application security testing announcement](https://about.gitlab.com/blog/gitlab-gartner-mq-ast-2026/), [GitLab — linked DevSecOps recognition](https://about.gitlab.com/blog/gitlab-leader-2026-gartner-mq-devsecops-platforms/), [GitLab — report access page](https://about.gitlab.com/resources/gartner-mq-appsec/)*

### [How to deploy AI Gateway for Duo Agent Platform with Amazon Bedrock](https://about.gitlab.com/blog/deploy-ai-gateway-duo-agent-platform/)
*Self-managed AI integration requires coordinated identity and infrastructure configuration, not just a model endpoint.*

GitLab’s guide describes an AI Gateway running on AWS EC2 between an AWS-hosted GitLab Self-Managed instance and Amazon Bedrock. The gateway routes model requests and verifies tokens issued by the GitLab instance. Configuration spans the GitLab instance, EC2 host, AWS IAM, and GitLab administrator settings, with the gateway configured before administrators enable and manage the capabilities.

The operational emphasis is dependency ordering and verification at each step, which the guide presents as a way to keep failures locatable. This is a controlled AWS-hosted inference arrangement, not evidence that inference occurs entirely on an organization’s own machines. GitLab frames it around approved models, security policies, and compliance requirements; the supplied excerpt does not establish particular compliance certifications or complete data-flow guarantees.

*Sources: [GitLab](https://about.gitlab.com/blog/deploy-ai-gateway-duo-agent-platform/)*

### [What keeps CTOs up at night? An AI agent’s next move.](https://thenewstack.io/kubernetes-ai-agent-approvals/)
*Agent safety requires attention to consequential actions, not just healthy infrastructure indicators.*

The New Stack’s podcast features Deepak Goel, Nutanix’s chief technology officer for cloud native, discussing infrastructure for safe, scalable agentic AI deployments. Its opening contrasts a green Kubernetes dashboard with a missing customer record. In the supplied material, that is editorial framing, not a documented incident with an identified cause.

The distinction is important: infrastructure health and acceptable application behavior are different questions. An agent’s ability to perform an operation does not by itself establish that the operation should proceed. However, the excerpt contains no substantive interview discussion, approval design, or implementation guidance. The additional linked stories likewise lack supplied excerpts, so they cannot establish how development speed, resilience, or delivery gaps were measured.

*Sources: [The New Stack — agent approvals](https://thenewstack.io/kubernetes-ai-agent-approvals/), [The New Stack — additional resilience link](https://thenewstack.io/ai-development-speed-resilience/), [The New Stack — additional delivery-gap link](https://thenewstack.io/ai-coding-delivery-gap/)*

### [Cron job hosting in 2026: GitHub Actions vs Cloudflare Workers vs Vercel vs Render vs Railway](https://dev.to/hpoyrazk/cron-job-hosting-in-2026-github-actions-vs-cloudflare-workers-vs-vercel-vs-render-vs-railway-3ecb)
*Scheduling comparisons need to distinguish frequency, timing variability, execution budget, and commercial bias.*

The vendor-authored comparison reports materially different free scheduling constraints. GitHub Actions is described as supporting intervals no shorter than five minutes, with runs potentially late or dropped during busy periods. Cloudflare Workers Cron Triggers are described as supporting every-minute schedules with 10 ms of CPU per free-plan run. The article distinguishes Vercel Hobby Cron Jobs’ daily limit from newer Schedules’ 15-minute frequency and up to 15 minutes of jitter.

Those differences mean a nominal schedule interval is not enough to select a platform for a time-sensitive or compute-heavy job. The excerpt also says Render and Railway run scheduled commands with billing while they execute. Its author discloses building competing service Gregale and using AI assistance; the reported roughly one-second start delay in Gregale’s test is not independent comparative evidence. The linked vendor documentation is not supplied here for verification.

*Sources: [Dev.to](https://dev.to/hpoyrazk/cron-job-hosting-in-2026-github-actions-vs-cloudflare-workers-vs-vercel-vs-render-vs-railway-3ecb), [Gregale — original article](https://gregale.dev/articles/run-script-on-schedule-cron-hosting-compared)*

## Security

### [Hackers Exploit 10 Veeam and OpenEMR Vulnerabilities in Active Cyberattacks](https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html)
*Reported exploitation makes patch status urgent, but the excerpt establishes only part of the headline’s scope.*

The Hacker News reports that the Canadian Centre for Cyber Security warned of active exploitation of two patched Veeam Service Provider Console vulnerabilities. Veeam addressed them in August 2026 in version 9.3.0.35057. The supplied excerpt identifies CVE-2026-58072, scored CVSS 9.0, as allowing arbitrary file writes on the management server; its description then cuts off.

For affected operators, the actionable distinction is between a patch being available and the deployed environment having received it. The headline references ten Veeam and OpenEMR vulnerabilities, but the supplied text does not enumerate them, describe the second Veeam flaw, or explain the OpenEMR activity. No complete vulnerability inventory, attack chain, or conclusion about compromise can responsibly be derived from this excerpt.

*Sources: [The Hacker News](https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html)*

### [The State of Cybersecurity in the Age of AI](https://thehackernews.com/2026/12/the-state-of-cybersecurity-in-age-of-ai.html)
*The supplied overview connects AI security to existing identity, vulnerability, and visibility concerns, but offers little concrete evidence.*

The excerpt describes an expanding attack surface spanning cloud environments, interconnected applications, digital assets, and AI systems. It also highlights attackers exploiting identities, vulnerabilities, and visibility gaps. The material is framed around insights from companies shaping cybersecurity, but stops before identifying those companies or presenting their substantive contributions.

Its useful analytical framing is that AI systems belong within wider security operations rather than replacing established concerns with an entirely separate agenda. Yet the supplied text contains no incident data, trend measurements, product assessments, or evaluated defenses. It supports a broad discussion of priorities, not a conclusion about the rate of change or which innovations provide demonstrated protection.

*Sources: [The Hacker News](https://thehackernews.com/2026/12/the-state-of-cybersecurity-in-age-of-ai.html)*

### [Rust, Post-Quantum Cryptography, and You](https://rustfoundation.org/media/rust-post-quantum-cryptography-and-you/)
*The topic is relevant to cryptographic migration, but the supplied material contains no technical account to evaluate.*

This selection provides the Rust Foundation article’s title and a Lobsters discussion link, without an article excerpt. It establishes the subject—Rust and post-quantum cryptography—but not any announced library, supported algorithm, migration recommendation, security assessment, or benchmark. The accompanying links similarly have no supplied explanatory text.

For software professionals, the central evaluation questions would include implementation maturity, interoperability, and the specific cryptographic use case being addressed. Those are analytical considerations, not reported conclusions from this article. The selection cannot establish that Rust-based software is already post-quantum-ready, or that the additional links corroborate a particular technical claim. A more detailed account would require source material beyond what was supplied.

*Sources: [Rust Foundation](https://rustfoundation.org/media/rust-post-quantum-cryptography-and-you/), [Lobsters discussion](https://lobste.rs/s/k9tob0/rust_post_quantum_cryptography_you), [Additional supplied link — bauer.codes](https://bauer.codes/post/2026/12/post-quantum-github-ssh/), [Additional supplied link — fzakaria.com](https://fzakaria.com/2026/12/04/software-purpose-built-for-nix), [Additional supplied link — Polyproto](https://polyproto.org/blog/2026/12/04/pqc-situation)*

## AI/ML

### [Talk Python: Hello Python 3.15, now we can use 3.11](https://simonwillison.net/2026/Dec/4/talk-python/)
*The episode connects Python version choices with Datasette projects, without supplying the underlying compatibility argument.*

Simon Willison announces his appearance on Michael Kennedy’s Talk Python podcast, discussing Datasette Lite, Datasette Agent, and his earlier explanation of why Python 3.15 means he can start using Python 3.11. The announcement also mentions the Python Software Foundation’s annual fundraiser and the PyCon US 2027 call for proposals, with a December 19 deadline.

The counterintuitive version framing invites a distinction between the newest available release and the version a project chooses to use. However, the supplied announcement does not explain Willison’s rationale, so attributing it to a particular dependency or support policy would be speculation. Likewise, mentioning Datasette Agent does not establish its model integrations, capabilities, or reliability. This is a pointer to a discussion, not a supplied technical release report.

*Sources: [Simon Willison — episode announcement](https://simonwillison.net/2026/Dec/4/talk-python/), [Talk Python — episode](https://talkpython.fm/episodes/show/571/hello-python-3.15-now-we-can-use-3.11), [Simon Willison — additional Datasette Lite link](https://simonwillison.net/2026/Dec/4/datasette-lite/), [Simon Willison — linked Python version argument](https://simonwillison.net/2026/Oct/12/python-3-15/), [PyCon US — proposal guidelines](https://us.pycon.org/2027/speaking/guidelines/), [Python Software Foundation — fundraiser](https://donate.python.org/)*

### [Quoting Lawrence Lessig](https://simonwillison.net/2026/Dec/5/lawrence-lessig/)
*Lessig challenges unequal judgments about delegated writing, rather than demonstrating equivalence between AI and human assistance.*

Willison reproduces Lawrence Lessig’s argument that society routinely accepts influential people using staff to prepare writing and speeches, while criticizing ordinary people for using AI assistance. Lessig calls for consistency: if assisted authorship merits shame, that judgment should not depend on whether the assistance comes from software or staff available to powerful people.

For software professionals, the argument usefully separates social permission to use assistance from responsibility for the resulting work. Accepting delegation does not settle questions of accuracy, disclosure, attribution, or accountability. The supplied passage is a normative argument about unequal treatment, not empirical evidence that AI and human collaborators behave identically. Its strongest contribution is a challenge to status-based double standards, rather than a complete policy for AI-generated work.

*Sources: [Simon Willison](https://simonwillison.net/2026/Dec/5/lawrence-lessig/), [Lawrence Lessig — quoted statement](https://twitter.com/lessig/status/2117700723345338412)*

## Quick Reads

---

- **[Software Engineer to Project Manager: What Actually Changed](https://dev.to/anas_abdullah/software-engineer-to-project-manager-what-actually-changed-2h7b)** — The author describes the move from software engineering to project management as a personal account rather than a list of career tips. *Source: [Dev.to (Top)](https://dev.to/anas_abdullah/software-engineer-to-project-manager-what-actually-changed-2h7b)*

- **[A scoreboard that survives refresh, and three real localStorage traps](https://dev.to/no_momo/a-scoreboard-that-survives-refresh-and-three-real-localstorage-traps-3nii)** — This article explores persisting a client-side scoreboard across refreshes and mobile tab shutdowns, highlighting three localStorage pitfalls. *Source: [Dev.to (Top)](https://dev.to/no_momo/a-scoreboard-that-survives-refresh-and-three-real-localstorage-traps-3nii)*

- **[Do Not Touch This Function](https://dev.to/aheadkit/do-not-touch-this-function-20o7)** — This fictional installment of “The Unspoken Code” opens with a warning not to touch `reconcile_ledger`. The author explicitly labels the story as fiction, not a real-life account. *Source: [Dev.to (Top)](https://dev.to/aheadkit/do-not-touch-this-function-20o7)*

- **[Google Chrome to Distrust P-256 CA Keys in March 2027 Amid Growing Cryptography Concerns](https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html)** — The Hacker News reports that Chrome plans to stop trusting certificate chains that rely on ECDSA P-256 certificate authority keys in March 2027. *Source: [The Hacker News](https://thehackernews.com/2026/12/google-chrome-to-distrust-p-256-ca-keys.html)*

- **[Friday Squid Blogging: Giant Squid in Newfoundland](https://www.schneier.com/blog/archives/2026/12/friday-squid-blogging-giant-squid-in-newfoundland-2.html)** — This Friday Squid Blogging entry highlights giant squid in Newfoundland and links to a marine biologist’s explanation of the science behind a show. *Source: [Schneier on Security](https://www.schneier.com/blog/archives/2026/12/friday-squid-blogging-giant-squid-in-newfoundland-2.html)*

- **[Java Annotated Monthly – December 2026](https://blog.jetbrains.com/idea/2026/12/java-annotated-monthly-december-2026/)** — JetBrains’ December roundup covers November’s Java developments, including a security scare that prompted patching, a new IntelliJ IDEA release, and JDK 28 news. *Source: [JetBrains Blog](https://blog.jetbrains.com/idea/2026/12/java-annotated-monthly-december-2026/)*

- **[Ghostty’s creator built a terminal that keeps AI coding agents running after you disconnect](https://thenewstack.io/rex-terminal-coding-agents/)** — The New Stack covers a terminal from Ghostty’s creator designed to keep AI coding agents running after users disconnect. *Source: [The New Stack](https://thenewstack.io/rex-terminal-coding-agents/)*

- **[Firefox 159 Enables CSS Scroll-Driven Animations, Completing Baseline Support Across Major Browsers](https://www.infoq.com/news/2026/12/firefox-159-scroll-animations/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)** — InfoQ reports that Firefox 159 enables CSS scroll-driven animations, completing Baseline support across major browsers. *Source: [InfoQ](https://www.infoq.com/news/2026/12/firefox-159-scroll-animations/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

- **[Vagueposting Is Fueling AI-Related Encryption Panic](https://www.wired.com/story/ai-vagueposting-is-fueling-encryption-panic/)** — Wired examines how confusing statements, misleading speculation, and silence from prominent technology voices have fueled AI-related encryption fears. *Source: [Wired](https://www.wired.com/story/ai-vagueposting-is-fueling-encryption-panic/)*

- **[Quiz: Emacs: The Best Python Editor?](https://realpython.com/quizzes/emacs-the-best-python-editor/)** — This quiz tests Emacs knowledge for Python development, covering buffers, the init file, and running, debugging, and committing code within the editor. *Source: [Real Python](https://realpython.com/quizzes/emacs-the-best-python-editor/)*

- **[In new SEC filing, Nvidia faults its own bosses as Huang probe continues](https://techcrunch.com/2026/12/04/in-new-sec-filing-nvidia-faults-its-own-bosses-as-huang-probe-continues/)** — TechCrunch reports that Nvidia cited a problem with the “tone at the top” when explaining its delayed quarterly report in an SEC filing, as the Huang probe continues. *Source: [TechCrunch](https://techcrunch.com/2026/12/04/in-new-sec-filing-nvidia-faults-its-own-bosses-as-huang-probe-continues/)*

- **[Presentation: The Hidden Power of Boring Problems](https://www.infoq.com/presentations/engineering-career-compounding-fundamentals/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)** — This presentation explores the value of seemingly boring problems through the lens of engineering fundamentals and career growth. *Source: [InfoQ](https://www.infoq.com/presentations/engineering-career-compounding-fundamentals/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

- **[Azure HorizonDB Reaches General Availability with Vector Search and AI Functions Inside PostgreSQ](https://www.infoq.com/news/2026/12/azure-horizondb-postgresql-ga/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)** — InfoQ reports that Azure HorizonDB has reached general availability with vector search and AI functions inside PostgreSQL. *Source: [InfoQ](https://www.infoq.com/news/2026/12/azure-horizondb-postgresql-ga/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

- **[Claude Code will now summarize your session at 400K tokens instead of 1M](https://thenewstack.io/claude-code-400k-autocompact/)** — The New Stack reports that Claude Code’s session summarization threshold is moving from 1 million tokens to 400,000. *Source: [The New Stack](https://thenewstack.io/claude-code-400k-autocompact/)*

- **[Google just gave Antigravity a voice. Here’s why developers will now talk to their codebase.](https://thenewstack.io/gemini-live-voice-coding/)** — The New Stack covers Google’s addition of voice capabilities to Antigravity and their potential use for interacting with a codebase. *Source: [The New Stack](https://thenewstack.io/gemini-live-voice-coding/)*

- **[Detecting Police Cars Using Wi-Fi and Bluetooth](https://www.schneier.com/blog/archives/2026/12/detecting-police-cars-using-wi-fi-and-bluetooth.html)** — This post discusses SØPHIA, an Android app described as detecting police cars using Wi-Fi and Bluetooth. *Source: [Schneier on Security](https://www.schneier.com/blog/archives/2026/12/detecting-police-cars-using-wi-fi-and-bluetooth.html)*

- **[CISA Warns of 3 Critical PingIDM and Azure API Management Flaws Under Active Exploitation](https://thehackernews.com/2026/12/cisa-warns-of-3-critical-pingidm-and.html)** — The Hacker News reports that CISA warned of three critical flaws affecting PingIDM and Azure API Management that are under active exploitation. *Source: [The Hacker News](https://thehackernews.com/2026/12/cisa-warns-of-3-critical-pingidm-and.html)*

- **[Commercial iPhone Spyware UltraMob Went Undetected on Apple's App Store for Six Months](https://thehackernews.com/2026/12/commercial-iphone-spyware-ultramob-went.html)** — The Hacker News reports that Italian spyware vendor Robco SpA placed UltraMob in Apple’s App Store, where it remained undetected for six months. *Source: [The Hacker News](https://thehackernews.com/2026/12/commercial-iphone-spyware-ultramob-went.html)*

- **[Economics](https://www.anthropic.com/research/team/economics)** — Anthropic’s Economics page sits within its research team section; the supplied description provides company background but no specific economic findings. *Source: [Anthropic Blog](https://www.anthropic.com/research/team/economics)*

- **[AWS open-sources Strands Stash so Claude Code and Codex can pull context from a single folder](https://thenewstack.io/aws-strands-stash-context/)** — The New Stack reports that AWS has open-sourced Strands Stash, allowing Claude Code and Codex to pull context from a single folder. *Source: [The New Stack](https://thenewstack.io/aws-strands-stash-context/)*

- **[Post-quantum certificate changes coming to Microsoft Edge](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/)** — Microsoft’s Edge developer blog outlines upcoming post-quantum certificate changes, citing recent developments including an NSA advisory. *Source: [Microsoft Edge Dev Blog](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/)*

- **[AWS Introduces Greenlight to Draft and Formally Verify Policies for AI Agents](https://www.infoq.com/news/2026/12/aws-greenlight-agents/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)** — InfoQ covers AWS Greenlight, a tool for drafting and formally verifying policies for AI agents. *Source: [InfoQ](https://www.infoq.com/news/2026/12/aws-greenlight-agents/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

- **[CircleCI Expands Smarter Testing to Reduce CI/CD Costs and Accelerate AI-Driven Development](https://www.infoq.com/news/2026/12/circleci-ai-testing/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)** — InfoQ reports that CircleCI is expanding its smarter testing capabilities with the aim of reducing CI/CD costs and accelerating AI-driven development. *Source: [InfoQ](https://www.infoq.com/news/2026/12/circleci-ai-testing/?utm_campaign=infoq_content&utm_source=infoq&utm_medium=feed&utm_term=global)*

- **[Yo is back to remind us of a time when the internet was fun](https://techcrunch.com/2026/12/04/yo-is-back-to-remind-us-of-a-time-when-the-internet-was-fun/)** — The one-word messenger that went viral in 2014 has been rebooted with end-to-end encryption and widgets, according to TechCrunch. *Source: [TechCrunch](https://techcrunch.com/2026/12/04/yo-is-back-to-remind-us-of-a-time-when-the-internet-was-fun/)*

- **[India gives global startup investors a clearer tax playbook after Tiger Global setback](https://techcrunch.com/2026/12/04/india-gives-global-startup-investors-a-clearer-tax-playbook-after-tiger-global-setback/)** — TechCrunch reports that months of industry lobbying have clarified how overseas investors can claim tax treaty benefits in India following the Tiger Global setback. *Source: [TechCrunch](https://techcrunch.com/2026/12/04/india-gives-global-startup-investors-a-clearer-tax-playbook-after-tiger-global-setback/)*

- **[TSMC adds $100B to Arizona factory because everyone is thirsty for chips](https://techcrunch.com/2026/12/04/tsmc-adds-100b-to-arizona-factory-because-everyone-is-thirsty-for-chips/)** — TechCrunch reports that TSMC plans to invest another $100 billion in its new Arizona chip factory. *Source: [TechCrunch](https://techcrunch.com/2026/12/04/tsmc-adds-100b-to-arizona-factory-because-everyone-is-thirsty-for-chips/)*

- **[TSMC breaks ground on fifth Arizona chipmaking plant](https://www.theverge.com/gadgets/1050784/tsmc-us-chipmaking-groundbreaking-3nm)** — The Verge reports that TSMC broke ground on its fifth Arizona chipmaking facility on Friday, citing CNBC and the Associated Press. *Source: [The Verge - Tech](https://www.theverge.com/gadgets/1050784/tsmc-us-chipmaking-groundbreaking-3nm)*

- **[Expanding AI access for California’s public servants](https://openai.com/index/expanding-ai-access-california-government)** — OpenAI says eligible California state and local agencies can access ChatGPT Enterprise with no monthly per-user platform fee and a 50% discount on usage. *Source: [OpenAI Blog](https://openai.com/index/expanding-ai-access-california-government)*

- **[Meta Long Memory Search Modeling: How Meta Is Scaling Extended History Context for Ads Recommendation Modeling](https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search/)** — Meta describes Long Memory Search Modeling, its machine learning technology for using longer user engagement histories to improve ad recommendations. *Source: [Meta Engineering](https://engineering.fb.com/2026/12/04/ml-applications/meta-long-memory-search/)*

- **[DigitalOcean Secrets Manager is now generally available: Manage credentials for your agents and applications in one place](https://www.digitalocean.com/blog/secrets-manager-now-generally-available)** — DigitalOcean announces general availability of Secrets Manager for centralized credential management across agents and applications. The post raises the question of whether agents need direct access to the secrets used for tool calls. *Source: [DigitalOcean Blog](https://www.digitalocean.com/blog/secrets-manager-now-generally-available)*