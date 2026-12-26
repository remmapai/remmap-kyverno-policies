# Disallow latest and Untagged Images

An image referenced by the mutable latest tag, or with no tag at all (which resolves to latest), can change between pulls and makes deployments irreproducible. This policy rejects such references on every container, init container, and ephemeral container. Images pinned by digest (name@sha256:...) are allowed, and registry ports such as localhost:5000/app are handled correctly.

| Field | Value |
|---|---|
| Policy | `disallow-latest-tag` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Best Practices |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `disallow-latest-or-untagged` |

## Standards mapping

- Best practice: reproducible image references

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/disallow-latest-tag/disallow-latest-tag.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy disallow-latest-tag --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/disallow-latest-tag
```

`tests/disallow-latest-tag/violating.yaml` contains resources the policy must reject, and `tests/disallow-latest-tag/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
