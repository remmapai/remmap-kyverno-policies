# Disallow Privilege Escalation

allowPrivilegeEscalation controls whether a process can gain more privileges than its parent, for example through setuid binaries. The Pod Security Standards (Restricted) profile requires it to be false. This policy requires securityContext.allowPrivilegeEscalation to be explicitly set to false on every container, init container, and ephemeral container.

| Field | Value |
|---|---|
| Policy | `disallow-privilege-escalation` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Pod Security Standards (Restricted) |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `privilege-escalation` |

## Standards mapping

- Pod Security Standards: Restricted
- CIS Kubernetes Benchmark: minimize admission of containers with allowPrivilegeEscalation

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/disallow-privilege-escalation/disallow-privilege-escalation.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy disallow-privilege-escalation --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/disallow-privilege-escalation
```

`tests/disallow-privilege-escalation/violating.yaml` contains resources the policy must reject, and `tests/disallow-privilege-escalation/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
