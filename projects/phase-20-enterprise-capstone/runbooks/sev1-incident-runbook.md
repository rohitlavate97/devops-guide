# SEV-1 Incident Response Runbook — NexusFlow Platform

## Trigger Criteria (Page 24×7, Response `< 5 min`)
- Core Order/Billing API fast burn (`14.4×` error rate across both `1h` and `5m` windows).
- Confirmed or suspected cross-tenant RAG data leakage or secret exposure.
- Total LLM/ML outage where hosted fallback routing in LiteLLM also fails.
- Data corruption or accidental destructive action bypassing HITL approval.

## First 10 Minutes (Stabilize First, Debug Second)
1. **Declare Incident & Roles:** Assign **Incident Commander (IC)**, **Comms Lead**, and **Ops Lead**. Start UTC log.
2. **Pull Single Trace Context:** Grab failing `traceparent` / `trace_id` from Grafana/Loki or Langfuse `v4`.
3. **Contain / Mitigate Immediately:**
   - **Bad rollout:** Abort Argo Rollouts canary or rollback GitOps commit (`git revert` + Argo CD sync).
   - **Cross-tenant leak / injection storm:** Disable offending RAG tenant route or revoke tool credentials via OpenBao/Vault; rotate impacted keys.
   - **Runaway LLM/Agent spend:** Lower LiteLLM tenant TPM cap to `0` or activate `max_steps=0` kill switch; switch route to fallback model/cached response.
   - **Primary AZ/Region failure:** Confirm RDS Multi-AZ failover (`< 60s`); if regional outage exceeds 15 min, execute Route 53 failover to DR warm standby.
4. **Update Status Page:** Every `15 min` until mitigated, then confirm sustained green SLO window (`>= 30 min`).

## 48-Hour Follow-Up (Mandatory)
- Publish blameless postmortem with exact UTC timeline, affected tenants, error budget consumed, root cause, contributing guardrail gaps, and owned preventive action items (with automated CI/Kyverno/alert verification).
