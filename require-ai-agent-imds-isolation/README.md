# Require IMDS Isolation for AI Agent Workloads

AI agent workloads run model-directed code and tool calls, so a prompt injection can turn into requests from inside the Pod. On cloud nodes, a Pod can normally reach the instance metadata service at 169.254.169.254 and obtain node credentials. This policy applies to Pods labeled app.kubernetes.io/component=ai-agent or remmap.com/ai-workload=true. Those Pods must not set hostNetwork to true, and they must declare egress isolation with the annotation remmap.com/imds-blocked=true or the label remmap.com/egress-isolated=true, which records that a NetworkPolicy or node-level control blocks egress to the instance metadata service. Pair this policy with a NetworkPolicy that denies egress to 169.254.169.254/32 for the labeled Pods.

| Field | Value |
|---|---|
| Policy | `require-ai-agent-imds-isolation` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | AI Workload Security |
| Severity | high |
| Subject | Pod |
| Default action | Audit |
| Rules | `ai-agent-no-host-network`, `ai-agent-imds-egress-isolation` |

## Standards mapping

- Cloud instance metadata hardening guidance: block Pod access to 169.254.169.254
- OWASP guidance for LLM applications: limit the blast radius of agent tool execution

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/require-ai-agent-imds-isolation/require-ai-agent-imds-isolation.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy require-ai-agent-imds-isolation --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/require-ai-agent-imds-isolation
```

`tests/require-ai-agent-imds-isolation/violating.yaml` contains resources the policy must reject, and `tests/require-ai-agent-imds-isolation/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
