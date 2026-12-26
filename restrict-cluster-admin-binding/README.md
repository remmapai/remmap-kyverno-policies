# Restrict cluster-admin Bindings

Binding the cluster-admin ClusterRole grants unrestricted control of the cluster. This policy rejects ClusterRoleBinding and RoleBinding objects that reference cluster-admin when any subject is not a system identity. Subjects whose name starts with system: (such as the system:masters group and system:kube-* users) and ServiceAccounts in the kube-system namespace are treated as system identities. A RoleBinding that references cluster-admin grants cluster-admin rights inside its namespace, so it is checked the same way. Bindings whose own name starts with system: are excluded because they are managed by Kubernetes.

| Field | Value |
|---|---|
| Policy | `restrict-cluster-admin-binding` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | RBAC Security |
| Severity | high |
| Subject | ClusterRoleBinding, RoleBinding |
| Default action | Audit |
| Rules | `restrict-cluster-admin-binding` |

## Standards mapping

- CIS Kubernetes Benchmark: minimize cluster-admin usage
- Kubernetes RBAC good practices: least privilege

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/restrict-cluster-admin-binding/restrict-cluster-admin-binding.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy restrict-cluster-admin-binding --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/restrict-cluster-admin-binding
```

`tests/restrict-cluster-admin-binding/violating.yaml` contains resources the policy must reject, and `tests/restrict-cluster-admin-binding/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
