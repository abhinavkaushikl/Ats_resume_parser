# Fixed facts (never change)

## Roles (official titles, company, location, dates)
| # | Official title | Company | Location | Dates |
|---|---|---|---|---|
| 1 | Senior AI Engineer | United Health Group | Bengaluru, India | Nov 2025 - Present |
| 2 | Senior Machine Learning Engineer | Viavi Solutions | Chennai, India | Sep 2024 - Nov 2025 |
| 3 | Data Scientist | Viavi Solutions | Bengaluru, India | Nov 2021 - Sep 2024 |
| 4 | Data Analyst | Optum | Gurugram, India | Jun 2021 - Nov 2021 |
| 5 | Data Engineer | Nippon Data Systems | Gurugram, India | Nov 2019 - May 2021 |
| 6 | Associate Consultant | Saksoft | Gurugram, India | Dec 2017 - Nov 2019 |

Titles of roles 1 and 2 follow the JD family (table in SKILL.md). Roles 3-6 always keep their official title.

## Education (in build_resume.py, fixed)
- MSc Machine Learning and AI, Liverpool John Moores University, Jan 2021 - Jan 2023
- B.Tech Information Technology, Jamia Hamdard, Aug 2013 - Aug 2017

## Certifications (in build_resume.py, fixed; also in every summary)
- Claude Certified Architect - Foundations (CCA-F) (Anthropic)
- Claude Certified Developer - Foundations (CCDV-F) (Anthropic)

## Languages
- `English: Native` always.
- Add `German: A1 (pursuing)` only when the job is in Germany, Austria or Switzerland, or the JD mentions German. Set `"german_ok": true` in the spec then.

## Open source (public GitHub repos, github.com/abhinavkaushikl)
Data_scientist_Workflows (Data Scientist Agents), Agent_eval_harness_engine (Auto Evals Bot), evalforge (production
log-to-evaluation dataset builder), RFP_agents, vulnearability_security_agents (Security Assessment Agents),
Crowdstalking_agents (Crowd Monitoring Agents), Thinking_tree_Portal- (ThinkTree.AI), finetuning_implementaion and
Finetuning_GPT2 (LLM fine-tuning), LLM_inferencing, RagbasedRecommender, restro_Absa_nlp (aspect-based sentiment NLP),
conversationIQ-Transcript-generator (real-time sales transcription), Servicenow_ticketing_tool (SLA ticket automation).
Never name JPMorganFraudML or anything JPMorgan.

## Master skills (start here; reorder and ADD JD terms, never remove)
- Programming & Backend: Python, SQL, Spark SQL, PySpark, Pandas, NumPy, AsyncIO, Concurrency, FastAPI, SQLAlchemy, Flask, REST API, Pydantic, PydanticAI, TypeScript, Node.js, Next.js, HTML, Unix
- Agents & GenAI: Agentic AI, Multi-Agent Systems, Agent Orchestration, Tool Calling, MCP (Model Context Protocol), LangGraph, LangChain, Google ADK, LlamaIndex, RAG, Agentic RAG, HyDE, Claude, OpenAI, Gemini, Amazon Bedrock, Google Vertex AI, Amazon Textract, Embeddings, Prompt Engineering, LLM Reasoning, Cross-Encoder, LLM Fine-Tuning, Hugging Face Transformers, NLP
- Evaluation & Observability: LLM Evaluation, LLM-as-Judge, Regression Testing, Unit and Integration Tests, LangSmith, OpenTelemetry, ELK, Logging, Metrics, Tracing
- Reliability & Security: Asynchronous Workflows, Temporal, Retries and Failover, Rate Limiting, RBAC, SSO, PII Detection and Redaction, Authorization, Multi-Tenant Systems, Tenant Isolation, Input Validation, Load Testing, SLOs, On-call, Incident Response, Postmortems
- Machine Learning & Statistics: PyTorch, TensorFlow, Scikit-learn, XGBoost, LightGBM, Random Forest, Isolation Forest, LSTM, Transformers, BERT, Sentence-BERT, DBSCAN, PrefixSpan, Gaussian Processes, Time Series Forecasting, Holt-Winters, Anomaly Detection, Propensity Modelling, Feature Engineering, Hypothesis Testing, A/B Testing, Confidence Intervals, Bootstrap, Deep Learning
- Cloud & DevOps: AWS, Amazon SageMaker, Amazon S3, Azure, GCP, Docker, Kubernetes, Terraform, Jenkins, Bamboo, Bitbucket, CI/CD, MLflow, DVC, Airflow, Vercel
- Data & Messaging: PostgreSQL, pgvector, MySQL, TimescaleDB, MongoDB, ClickHouse, Cosmos DB, ArangoDB, Vector DB, Redis, Kafka, Celery, Message Queues, Databricks, Delta Live Tables, Databricks Vector Search, BigQuery, Apache Spark, SAP HANA, Supabase
- Analytics & BI: Power BI, QlikSense, Kibana, Dashboards, KPIs, Product Metrics, Experimentation, Data Storytelling, Stakeholder Management
- Product (product roles): Product Strategy, Roadmaps, Discovery, User Research, Prioritisation, Go-to-Market, Pricing, Requirements, Jira, Confluence
- Engineering Practice: Software Architecture, System Design, Design Docs and RFCs, Code Review, Refactoring, Reusable APIs and Libraries, Mentoring
- Workplace integrations: Slack, Zoom, Atlassian (Jira, Confluence) via MCP

## Confirmed facts beyond the pointer files (usable in bullets)
- UHG: Temporal long-running agent jobs (execution state, retries, cancellation, partial-failure recovery); LLM gateway used by several internal teams (routing, multi-provider failover, rate limits, quotas, cost attribution, self-service onboarding, design RFCs); RBAC/SSO, PII, Pydantic input validation, scoped MCP tool access; OpenTelemetry, online evals, load testing; code review and mentoring juniors; agents connected to Slack, Zoom, Jira, Confluence via MCP; AI roadmaps.
- Viavi: event correlation multi-tenant with each operator's data isolated; on-call, incidents, postmortems, SLOs for the SLA service; led and mentored a team of 4 (product framing); AIOps/GeoPerformance are commercial products (product work ~4 yrs).
- Optum: designed A/B tests for renewal-rewards plans.
- RFP Builder: tenant isolation.
- Policy KB agent (UHG, for Labcorp and an internal UHG team): extraction agent over KB policy documents, gap agents, HyDE retrieval. No numbers given yet.
- ThinkTree.AI (confirmed 2026-12-18): built with TypeScript and a full web stack (written as React, Next.js, TypeScript, Vercel serverless functions, MongoDB). Use it as full-stack TypeScript evidence for engineering JDs.
- Cleared by Abhinav 2026-12-18: AWS Lambda serverless workers alongside Temporal, and Datadog tracing of async jobs (UHG extraction agent). OK to use in engineering resumes.
- Cleared by Abhinav 2026-12-18 (Vinted): fine-tuned GPT-2 and open-weight models with LoRA on cloud GPUs and served with vLLM (open-source repos); BigQuery used for SQL; lab-report extraction covered photographed as well as scanned report images (vision-language).
- Confirmed by Abhinav 2026-12-18 (Adsquare): at Viavi (a geo company) he did causal inference on geo data with synthetic control, Bayesian structural time series and Geo-Lift, plus difference-in-differences; worked on very large (stated as terabyte-scale) geo and network data; derived estimators (e.g. Gaussian-process signal models).
- Confirmed by Abhinav 2026-12-18 (Flatiron): UHG/Labcorp work counts as healthcare and biopharma experience (Labcorp clinical lab and biopharma operations). Oncology not confirmed.
- Confirmed by Abhinav 2026-12-18 (Altana): 8+ years of customer-facing technical delivery across his 9 years (client-facing consultant at Saksoft, delivery to client stakeholder teams at Nippon and Optum, operator customers at Viavi, Labcorp/AARP at UHG). OK to state in FDE / deployment / consultant resumes.
- Confirmed by Abhinav 2026-12-18 (Tensordyne): works with vLLM and knows LLM inference internals (prefill/decode, attention, KV cache, MoE, batching, parallelism, quantization); currently learning Groq. OK for inference / ML-systems resumes; Groq written as "(learning)".
- Confirmed by Abhinav 2026-12-18 (N26): Saksoft work included investments / wealth data for financial-services clients (2 years, counts as investments-domain experience; no extra numbers given). Ran multivariate tests (Optum Renew Rewards plans) and specified product tracking events (UHG agent interactions).
- Confirmed by Abhinav 2026-12-18 (Aroundhome): has hands-on experience with Amazon SageMaker, dbt and Google Vertex AI (employer not stated; placed as SageMaker at Viavi SLA model, Vertex AI at Viavi forecasting, dbt at UHG Databricks - correct if wrong).
- Confirmed by Abhinav 2026-12-18 (HelloFresh): worked with workforce / labor-productivity data at UHG and Optum (no details or numbers given); hands-on with Databricks Lakeview and Genie, semantic layers / metric definitions (Power BI semantic model), dbt tests and docs, Snowflake, PowerPoint.
- Confirmed by Abhinav 2026-12-18 (Just Eat Takeaway): has run models on Kubernetes in production, used Flink / stream processing, built ETA / pricing / routing models, and built systems with high request volume (no numbers or employers given; placed as Viavi SLA model on Kubernetes with time-to-breach estimation, Viavi Kafka+Flink alarm streams, UHG cost-aware model routing).
- Stated by Abhinav 2026-12-19 (JET Customer Intelligence): built churn prediction at Saksoft (customer financial data) and at UHG (AARP medical-plan members); Optum Renew Rewards was a churn / retention programme. No numbers given.
- Confirmed by Abhinav 2026-12-19: he was team lead at both Viavi (team of 4) and UHG (3-person team). Written as 'As team lead, ...' in bullets; official titles unchanged.
- Confirmed by Abhinav 2026-12-19 (Manychat): RFP Builder and ThinkTree.AI were built by him end to end from scratch; RFP Builder has Redis caching, RBAC, Pydantic validation, Celery async queues, tenant isolation.
- Confirmed by Abhinav 2026-12-24 (Sonar): has used LLMs/agents to detect bugs and vulnerabilities in code, built datasets of code for training/evaluating models, and built/evaluated LLMs that explain code. Employer not stated; placed at UHG (code review, code-gen service). No research publications, thesis output or talks. Claude Certified Architect (Foundations) and TypeScript/Node.js at UHG also confirmed (see memory).
- Confirmed by Abhinav 2026-12-24 (Sonar): has done static analysis / AST work (tool and employer not stated; written as 'AST-based static analysis' combined with LLM agents, placed at UHG code review).
