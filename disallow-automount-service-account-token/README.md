# Disallow Automounting Service Account Tokens

By default Kubernetes mounts a service account token into every Pod. A compromised container can use that token to call the Kubernetes API with the service account's permissions. This policy requires automountServiceAccountToken to be set to false on the Pod unless the workload declares that it needs Kubernetes API access with the label remmap.com/kube-api-access=true. Workloads that talk to the API, such as operators and controllers, opt in with that label.

| Field | Value |
|---|---|
| Policy | `disallow-automount-service-account-token` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Best Practices |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `automount-service-account-token` |

## Standards mapping

- CIS Kubernetes Benchmark: minimize automounting of service account tokens
- NSA/CISA Kubernetes Hardening Guidance

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/disallow-automount-service-account-token/disallow-automount-service-account-token.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy disallow-automount-service-account-token --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/disallow-automount-service-account-token
```

`tests/disallow-automount-service-account-token/violating.yaml` contains resources the policy must reject, and `tests/disallow-automount-service-account-token/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
