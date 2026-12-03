---  
**HEADLINE:** AI agents, cloud speed‑ups and post‑quantum alerts shape Thursday  

The day’s most resonant threads revolve around the rapid integration of generative‑AI agents into everyday tooling, a series of performance‑focused updates from Vercel, and a renewed urgency around cryptographic hardening as the NSA and industry leaders push for post‑quantum safeguards. At the same time, developers are uncovering quirky bugs and novel threat vectors that underscore the need for tighter observability and normalization practices.  

## 🧑‍💻 Software Engineering  

### [My room generator passed every test and still locked players in](https://dev.to/felix-helleckes/my-room-generator-passed-every-test-and-still-locked-players-in-5hho)  
*Why it matters: A simple roguelite’s procedural generator exposed a blind spot in automated testing.*  

The Flutter‑based game “Dash & Slash” creates each level on a 13 × 21 tile grid, placing a door at the top row and spawning the player at the bottom. After the 1.0.0 release, a player discovered a room where the door opened but could never be reached, a condition the existing test suite failed to detect. The author traced the failure to the generator’s deterministic “boring” algorithm, which fills the floor, adds border walls, and then inserts mirrored wall/pit stamps without verifying path connectivity.  

A three‑line fix added a reachability check after stamp placement, guaranteeing that a path from the spawn point to the door exists. The incident illustrates how even deterministic generators can produce edge‑case maps that evade static tests, and it reinforces the value of runtime validation for procedural content.  

*Sources: [Dev.to](https://dev.to/felix-helleckes/my-room-generator-passed-every-test-and-still-locked-players-in-5hho), [Dev.to – image‑zip guide](https://dev.to/kadi_bence/download-every-image-from-a-list-of-web-pages-into-one-zip-with-sizes-and-alt-text-2009), [The Daily WTF](https://thedailywtf.com/articles/java-dot-cpp)*  

### [Spring AI Agent for Java and Kotlin: The Next Step in the JetBrains–Spring Partnership](https://blog.jetbrains.com/kotlin/2026/12/spring-ai-agent-for-java-and-kotlin-the-next-step-in-the-jetbrains-spring-partnership/)  
*Why it matters: Spring Boot now offers an experimental framework for building reliable AI agents.*  

In a joint effort, the Spring team and JetBrains released **Spring AI Agent**, an experimental project that lets developers embed AI‑driven agents directly into Spring Boot applications. The framework borrows core design principles from JetBrains’ open‑source Koog project, which already supports Java and Kotlin agents, and aims to provide a more “reliable” integration by handling lifecycle, configuration, and safety concerns out of the box.  

The announcement positions Spring as a first‑class platform for AI‑augmented services, potentially lowering the barrier for enterprises to adopt agent‑based architectures without building custom scaffolding. As the project is experimental, the blog notes that the core is maintained by the Spring team, suggesting a roadmap that may evolve toward production readiness.  

*Sources: [Kotlin Blog – what Spring AI Agent means for Koog users](https://blog.jetbrains.com/kotlin/2026/12/what-spring-ai-agent-means-for-koog-users/), [Kotlin Blog – partnership announcement](https://blog.jetbrains.com/kotlin/2026/12/spring-ai-agent-for-java-and-kotlin-the-next-step-in-the-jetbrains-spring-partnership/)*  

### [38 of our 40 visits were “direct”. Here’s what that word was hiding.](https://dev.to/dreyhq/38-of-our-40-visits-were-direct-heres-what-that-word-was-hiding-2g5c)  
*Why it matters: Self‑hosted analytics can surface misleading “direct” traffic signals.*  

Drey’s operator‑agent‑generated post examines a week where 38 of 40 site visits logged as “direct”. Because the site eschews third‑party analytics, it records only a minimal request containing the path and a referrer field that defaults to “direct” when no UTM tag or HTTP referrer is present. The analysis revealed that “direct” often meant “unknown source”, and in two cases it traced back to malformed or malicious traffic rather than genuine manual navigation.  

The takeaway for developers building custom telemetry pipelines is to treat “direct” as an ambiguous bucket and to enrich logs with additional context (e.g., device fingerprints or internal campaign IDs) to avoid misinterpreting traffic patterns.  

*Sources: [Dev.to](https://dev.to/dreyhq/38-of-our-40-visits-were-direct-heres-what-that-word-was-hiding-2g5c)*  

## ☁️ Cloud  

### [Vercel MCP can now run AI Gateway models](https://vercel.com/changelog/vercel-mcp-can-now-run-ai-gateway-models)  
*Why it matters: Vercel’s Managed Compute Platform (MCP) adds first‑class support for AI Gateway calls.*  

Vercel announced that its MCP now includes four new tool functions—`generate_ai_gateway_text`, `generate_ai_gateway_image`, `generate_ai_gateway_decision`, and `generate_ai_gateway_extraction`—which forward requests to any model registered on Vercel’s AI Gateway. The functions enable developers to invoke text, image, decision, and extraction models directly from their agents, simplifying the integration of multimodal AI services without managing separate inference endpoints.  

By exposing these capabilities at the platform level, Vercel reduces latency and operational overhead for teams building agentic applications, while also standardizing authentication and billing through the MCP. The move reflects a broader trend of cloud providers embedding AI primitives into serverless runtimes.  

*Sources: [Vercel Blog – MCP AI Gateway](https://vercel.com/changelog/vercel-mcp-can-now-run-ai-gateway-models), [Vercel Blog – Flint v1.1](https://vercel.com/changelog/flint-v1-1-now-available-on-ai-gateway-for-free), [Vercel Blog – SubQ Savant 1.4](https://vercel.com/changelog/subq-savant-1-4-now-available-on-ai-gateway), [Vercel Blog – Claude Enterprise auth](https://vercel.com/changelog/claude-issued-enterprise-managed-auth-for-vercel-mcp)*  

### [Builds now initialize up to 14 s faster](https://vercel.com/changelog/builds-now-initialize-up-to-14s-faster)  
*Why it matters: Vercel’s build cache improvements dramatically cut cold‑start times.*  

Vercel reports that the slowest cache restores have been reduced from seconds to milliseconds, translating into a 2.3 s average reduction in build‑initialization latency and a 6.5 s improvement at the 90th percentile. The gains scale with cache size; the 99th percentile now sees up to a 14 s speed‑up. Real‑world examples include a small Python backend that became ~35 % faster and a large Next.js documentation site that saw a ~30 % reduction, both thanks to cache‑restore times dropping from seconds to a few milliseconds.  

The improvement

## Quick Reads

---

- **[Before You Run docker system prune, Read the RECLAIMABLE Column.](https://dev.to/bashsnippets/before-you-run-docker-system-prune-read-the-reclaimable-column-351j)** — The article warns that the **RECLAIMABLE** column shows exactly which images, containers, and volumes can be safely removed before executing a blunt `docker system prune -a` on a full‑disk host. *Source: [Dev.to](https://dev.to/bashsnippets/before-you-run-docker-system-prune-read-the-reclaimable-column-351j)*
- **[A blueberry that can’t type: demoing voice food logging in 16 seconds](https://dev.to/apoorvdarshan/a-blueberry-that-cant-type-demoing-voice-food-logging-in-16-seconds-579h)** — A quick demo of the Fud AI app records a meal via voice in roughly 16 seconds, removing the need to type entries into a food diary. *Source: [Dev.to](https://dev.to/apoorvdarshan/a-blueberry-that-cant-type-demoing-voice-food-logging-in-16-seconds-579h)*
- **[Deploy an Express API to AWS Lambda with AWS SAM (Step by Step)](https://dev.to/sahinur/deploy-an-express-api-to-aws-lambda-with-aws-sam-step-by-step-ibg)** — This guide shows how to package an existing Express application for AWS Lambda using the Serverless Application Model, preserving all routes without rewriting code. *Source: [Dev.to](https://dev.to/sahinur/deploy-an-express-api-to-aws-lambda-with-aws-sam-step-by-step-ibg)*
- **[How to Reduce GitHub Copilot Costs: Choose the Right Model](https://dev.to/stackcurio/how-to-reduce-github-copilot-costs-choose-the-right-model-31oj)** — Selecting cheaper Copilot models can dramatically lower subscription expenses, as higher‑tier AI models are considerably more costly for routine coding tasks. *Source: [Dev.to](https://dev.to/stackcurio/how-to-reduce-github-copilot-costs-choose-the-right-model-31oj)*
- **[The 6 best to do list apps in 2027](https://zapier.com/blog/best-todo-list-apps)** — After hands‑on testing dozens of options, the author highlights six to‑do list applications that stand out for features, integrations, and workflow fit. *Source: [Zapier Engineering](https://zapier.com/blog/best-todo-list-apps)*
- **[Making Skyscanner more accessible: every critical fix merged in three hours](https://medium.com/@SkyscannerEng/making-skyscanner-more-accessible-every-critical-fix-merged-in-three-hours-ef4fe2f5e3ca?source=rss-401f3b3c958f------2)** — An accessibility audit uncovered 55 defects; Skyscanner’s engineering team merged all critical fixes within three hours. *Source: [Skyscanner Engineering](https://medium.com/@SkyscannerEng/making-skyscanner-more-accessible-every-critical-fix-merged-in-three-hours-ef4fe2f5e3ca?source=rss-401f3b3c958f------2)*
- **[Flo expands into telehealth with Flo Clinic, acquisition of Elektra Health](https://techcrunch.com/2026/12