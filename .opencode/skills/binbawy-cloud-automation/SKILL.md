---
name: binbawy-cloud-automation
description: Cloud worker operations, DevOps and CI/CD, monitoring, MCP tool integrations, event-driven systems, and WebSocket/realtime engineering.
compatibility: opencode
---

# BINBAWY Cloud Automation Skill

Use for cloud workers, scheduled automation, CI/CD, MCP integrations, monitoring, and real-time task coordination.

## Professional practice modules
- **devops-engineer:** Automate reproducible builds, deployments, configuration, health checks, rollback, and environment promotion.
- **monitoring-expert:** Define service-level indicators, logs, metrics, traces, alert thresholds, on-call runbooks, and error budgets.
- **mcp-developer:** Integrate tool servers with explicit schemas, scoped credentials, timeouts, retries, audit events, and tool allowlists.
- **websocket-engineer:** Use WebSockets or SSE for realtime status only where needed; handle auth, reconnect, backpressure, heartbeat, fanout, and graceful fallback.

## Worker reliability
Use durable queue claims, lease tokens, heartbeats, bounded task timeouts, idempotency keys, retry limits, dead-letter handling, and crash recovery. Keep worker execution separate from the public web request lifecycle. A worker must not hold a lease indefinitely or mark a task complete before artifacts and final state are durably stored.

## Cloud-first operations
Prefer managed free/low-cost services where practical, but verify quotas, sleep behavior, execution duration, egress, storage, and billing. Never promise 24/7 operation from a laptop or a scheduled runner with unsuitable runtime limits.

## Controls
Never place service credentials in frontend code. Require owner approval for paid infrastructure, production deployment, external communications, destructive operations, or permission expansion. Monitor spend and stop work safely when limits are reached.

## Output
Architecture, service configuration, worker lifecycle, retry/lease strategy, observability, cost assumptions, failure recovery, security controls, and deployment approval requirements.
