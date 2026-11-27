---
name: acme-crm
description: Acme CRM rollout, HubSpot and n8n
sources: [chat]
---
- [stated] n8n flow pulls leads from the enrichment API, checks HubSpot for an existing contact, then creates the contact and an SDR task
- [stated] Casebook: HubSpot search returned stale contacts because the search index lags writes by about 10 seconds; fix by reading the contact by id after create instead of searching
- [stated] Decision: keep numeric scoring in code and let the LLM only write the call brief text
- [stated] The n8n cloud plan limits executions per month, so batch enrichment calls into one run
