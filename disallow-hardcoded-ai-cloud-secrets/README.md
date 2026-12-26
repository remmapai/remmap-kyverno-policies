# Disallow Hardcoded AI and Cloud Secrets

API keys written directly into a workload manifest are visible to anyone who can read the manifest, Git history, or Helm values, and AI agent workloads commonly carry LLM provider keys. This policy rejects literal values for sensitive environment variables (OPENAI_API_KEY, ANTHROPIC_API_KEY, XAI_API_KEY, GEMINI_API_KEY, GOOGLE_API_KEY, AWS_SECRET_ACCESS_KEY, AWS_SESSION_TOKEN, GITHUB_TOKEN, and names ending in _API_KEY, _SECRET_KEY, _ACCESS_KEY, or _TOKEN), requires those variables to be sourced from valueFrom.secretKeyRef, and rejects any literal environment value that looks like a credential (OpenAI and Anthropic style sk- keys, AWS access key IDs beginning with AKIA or ASIA, GitHub tokens ghp_, gho_, ghu_, ghs_, ghr_, and github_pat_, xAI keys beginning with xai-, and Google API keys beginning with AIza). Literal values that are variable references such as $(OTHER_VAR) are allowed. Secret values are never echoed in policy messages.

| Field | Value |
|---|---|
| Policy | `disallow-hardcoded-ai-cloud-secrets` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | AI Workload Security |
| Severity | high |
| Subject | Pod |
| Default action | Audit |
| Rules | `sensitive-env-from-secret`, `credential-shaped-env-values` |

## Standards mapping

- CIS Kubernetes Benchmark: prefer Secrets over environment literals for credentials
- OWASP guidance for LLM applications: do not embed provider API keys in deployment manifests

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/disallow-hardcoded-ai-cloud-secrets/disallow-hardcoded-ai-cloud-secrets.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy disallow-hardcoded-ai-cloud-secrets --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/disallow-hardcoded-ai-cloud-secrets
```

`tests/disallow-hardcoded-ai-cloud-secrets/violating.yaml` contains resources the policy must reject, and `tests/disallow-hardcoded-ai-cloud-secrets/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
