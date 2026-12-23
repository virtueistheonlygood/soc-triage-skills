# Capability vocabulary

Use these labels in the inventory. The `ioc`, `investigate` and platform skills
ask for capabilities by these names.

| Capability | Meaning | Typical roles |
| --- | --- | --- |
| `alert.search` | find alerts, detections, issues, incidents by filter | edr, siem, sse, cnapp, email |
| `alert.get` | details of one alert by ID | all |
| `ioc.ti_lookup` | threat-intel reputation or context for an indicator | ti |
| `ioc.sighting_search` | search telemetry for an indicator (IP, domain, URL, hash, email) | edr, sse, edge, siem, email |
| `event.query` | free query over events or logs, in the platform's query language | siem, edr, edge |
| `entity.host` | host or device details | edr, cnapp, asset |
| `entity.user` | user or identity details and risk | idp, edr, sse, saas-audit |
| `entity.cloud_resource` | cloud resource, exposure, permissions | cnapp |
| `entity.saas_app` | SaaS app or instance details | sse |
| `entity.asset` | asset owner, environment, business criticality (CMDB or inventory) | org asset inventory or CMDB servers |
| `vuln.lookup` | vulnerabilities on an asset or by CVE | vuln |
| `audit.search` | admin or audit log search | saas-audit, edge, cnapp, idp |
| `case.read` / `case.write` | read or write tickets and cases | case |
| `response.contain` | isolate a host, disable a user, revoke sessions | edr, idp |
| `response.block` | block an indicator (IOC, URL list, firewall, WAF, Gateway) | edr, sse, edge, email |
| `admin.policy` | policies, exclusions, allowlists, rules, settings | all; never used by the skills |
| `meta.execute` | generic execute or raw API tool (including code-mode servers that run generated code against an API) | any; treat as response-capable |
| `web.fetch` | fetches, renders or screenshots URLs, runs a browser, resolves or scans hosts | browser, sandbox and URL-scanning servers; never used on indicators |
