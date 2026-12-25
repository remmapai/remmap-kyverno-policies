# Restrict Seccomp Profiles

Seccomp limits the system calls a container can make. The Pod Security Standards (Restricted) profile requires the RuntimeDefault or Localhost seccomp profile. This policy requires seccompProfile.type to be RuntimeDefault or Localhost at the Pod level or on every container, and rejects any container that sets Unconfined.

| Field | Value |
|---|---|
| Policy | `restrict-seccomp-profile` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Pod Security Standards (Restricted) |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `seccomp-restricted` |

## Standards mapping

- Pod Security Standards: Restricted
- CIS Kubernetes Benchmark: ensure the seccomp profile is set to RuntimeDefault

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.1.0/restrict-seccomp-profile/restrict-seccomp-profile.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy restrict-seccomp-profile --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/restrict-seccomp-profile
```

`tests/restrict-seccomp-profile/violating.yaml` contains resources the policy must reject, and `tests/restrict-seccomp-profile/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
