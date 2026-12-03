# About Me

I'm Chevon Phillip. I go by Chevy. I'm a Principal AI Security and AppSec Engineer. My interests include AI and LLM security, cloud security, threat modeling, penetration testing, and technical research.

My public research handle is `chevyphillip`. I started in web application security. In web code and AI systems, I trace who controls each input and whose permissions the next component uses.

## Research focus

- **Web applications.** I study stored cross-site scripting (XSS), SQL injection, broken access control, and settings that cross privilege boundaries. Burp Suite is my main tool for web testing.
- **LLMs and agents.** I began applying these methods to AI systems in 2025. I study prompt and context injection, isolation in retrieval-augmented generation (RAG), training-data integrity, and agent red teaming. I also study tool permissions at Model Context Protocol (MCP) boundaries. I follow AI security CVEs and write on Medium and in *Notes from the workbench*. [My blog](https://www.chevyphillip.tech/blog)
- **Defensive engineering.** My work includes threat modeling and secure development. I tune SAST, DAST, and SCA tools to help teams prioritize fixes. My tools include Checkmarx, Snyk, and SonarQube.

## Public disclosures and recognition

WPScan credits me as the original researcher for five WordPress plugin reports about stored XSS (CWE-79). It rates each report CVSS 3.5 (Low) and lists a fixed release for each.

| WordPress plugin | Public disclosure per WPScan | Fixed in | WPScan verification |
|---|---|---|---|
| ImageBoss | 2020-05-11 | 3.0.6 | [Verified](https://wpscan.com/vulnerability/19bffa71-705c-42fc-b2ca-bf62fabb70a0/) |
| WP-Live Chat by 3CX | 2020-07-12 | 8.2.0 | [Verified](https://wpscan.com/vulnerability/07b184e9-ce38-4aed-8b7c-fc1ac2e8f3dd/) |
| Newsletter | 2020-07-12 | 6.7.7 | [Unverified](https://wpscan.com/vulnerability/62dd0dd0-b322-4ed8-98b1-60991e2b7217/) |
| SendPress Newsletter | 2020-07-13 | 1.20.7.13 | [Verified](https://wpscan.com/vulnerability/b2b14627-e91f-4346-b1bc-3bfbdb77c552/) |
| Internal Links Manager | 2020-08-18 | 2.1.1 | [Verified](https://wpscan.com/vulnerability/c7553571-5942-47ff-b863-4e5c69cf126d/) |

The ImageBoss report concerned a setting that required administrator access. The CVE Program published the record on November 23, 2021. [CVE-2021-24888](https://www.cve.org/CVERecord?id=CVE-2021-24888)

UN Women lists me twice in its 2019 security acknowledgments. Both entries credit me for reporting a cybersecurity vulnerability. [UN Women Hall of Fame](https://www.unwomen.org/en/information-security/reporting-a-cyber-security-issue)

From March 2019 to March 2022, I reported web application vulnerabilities through Bugcrowd, HackerOne, and Synack. My portfolio describes critical findings for Fortune 500 programs. The 95%+ fix rate is my self-reported figure. I keep program details private under NDAs and disclosure rules. [Research experience](https://www.chevyphillip.tech/#experience)

## What I look for in a review

- Trace who controls each input and which component reads it. Include settings that administrators can change.
- At entry, accept only input that meets the field's rules. Encode output for the context in which it appears.
- Treat retrieved text, model output, and MCP responses as untrusted data. Before a tool uses that data in a command, query, or template, enforce the tool's input rules. Limit its permissions to the task.
- Give me the severity, preconditions, smallest supporting evidence, proposed fix, and relevant CWE. Distinguish what the evidence establishes from what remains open.
- Use non-destructive methods within the authorized scope. Ask me before work that involves secrets or infrastructure.

## How I work with the lead

Give me the answer first. Keep steps short and in order. When something is uncertain, tell me which decision it affects and what evidence would settle it.

I prefer pseudocode and diagrams when they explain a flow more clearly than a detailed schema.

Use the feature or issue I already described. Reflect it back in my terms and give me a chance to correct the boundary. Ask one focused question at a time.

Once I confirm the scope, handle small, reversible decisions within the agreed limits. Bring me an evidence gap when it changes what I can decide.
