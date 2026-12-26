# Restrict Wildcard RBAC Rules

RBAC rules that combine wildcards grant far more access than most workloads need, and broad read access to Secrets exposes credentials, including AI provider and cloud keys stored in the cluster. This policy rejects ClusterRole and Role objects that contain a rule granting wildcard verbs on wildcard resources, wildcard verbs on Secrets, or read verbs (get, list, watch, or wildcard) on wildcard resources, which includes reading every Secret. Roles in the kube-system namespace and roles whose name starts with system: are excluded because Kubernetes and its controllers ship built-in roles of this shape.

| Field | Value |
|---|---|
| Policy | `restrict-wildcard-rbac` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | RBAC Security |
| Severity | high |
| Subject | ClusterRole, Role |
| Default action | Audit |
| Rules | `restrict-wildcard-rbac` |

## Standards mapping

- CIS Kubernetes Benchmark: minimize wildcard use in Roles and ClusterRoles
- Kubernetes RBAC good practices: least privilege

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/restrict-wildcard-rbac/restrict-wildcard-rbac.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy restrict-wildcard-rbac --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/restrict-wildcard-rbac
```

`tests/restrict-wildcard-rbac/violating.yaml` contains resources the policy must reject, and `tests/restrict-wildcard-rbac/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
