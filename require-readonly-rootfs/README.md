# Require Read-Only Root Filesystem

A writable root filesystem lets an attacker modify binaries or drop tools inside a compromised container. This policy requires securityContext.readOnlyRootFilesystem to be true on every container and init container. Ephemeral debug containers are exempt because they are injected interactively and do not run application workloads.

| Field | Value |
|---|---|
| Policy | `require-readonly-rootfs` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Best Practices |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `read-only-root-filesystem` |

## Standards mapping

- CIS Kubernetes Benchmark: container hardening guidance
- NSA/CISA Kubernetes Hardening Guidance

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/require-readonly-rootfs/require-readonly-rootfs.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy require-readonly-rootfs --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/require-readonly-rootfs
```

`tests/require-readonly-rootfs/violating.yaml` contains resources the policy must reject, and `tests/require-readonly-rootfs/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
