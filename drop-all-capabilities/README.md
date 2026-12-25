# Drop All Capabilities

Linux capabilities grant subsets of root power. The Pod Security Standards (Restricted) profile requires containers to drop ALL capabilities and permits adding back only NET_BIND_SERVICE. This policy enforces both requirements on every container, init container, and ephemeral container.

| Field | Value |
|---|---|
| Policy | `drop-all-capabilities` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Pod Security Standards (Restricted) |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `require-drop-all`, `adding-capabilities-restricted` |

## Standards mapping

- Pod Security Standards: Restricted

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.1.0/drop-all-capabilities/drop-all-capabilities.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy drop-all-capabilities --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/drop-all-capabilities
```

`tests/drop-all-capabilities/violating.yaml` contains resources the policy must reject, and `tests/drop-all-capabilities/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
