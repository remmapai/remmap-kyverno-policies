# Disallow the default Namespace

Workloads placed in the default namespace are hard to isolate with RBAC and NetworkPolicy and are often left unprotected. This policy rejects Pods and workload controllers created in the default namespace.

| Field | Value |
|---|---|
| Policy | `disallow-default-namespace` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Best Practices |
| Severity | low |
| Subject | Pod, Workload |
| Default action | Audit |
| Rules | `disallow-default-namespace` |

## Standards mapping

- Best practice: namespace isolation

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.1.0/disallow-default-namespace/disallow-default-namespace.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy disallow-default-namespace --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/disallow-default-namespace
```

`tests/disallow-default-namespace/violating.yaml` contains resources the policy must reject, and `tests/disallow-default-namespace/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
