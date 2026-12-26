# Require Image Digests

Tags are mutable, so an image pulled today by tag can differ from the image that was reviewed and scanned. This policy requires every container, init container, and ephemeral container image to be pinned by an immutable sha256 digest (name@sha256:... or name:tag@sha256:...). A reference that carries a digest is accepted even when it also carries a tag, because the digest decides which content is pulled.

| Field | Value |
|---|---|
| Policy | `require-image-digest` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Supply Chain Security |
| Severity | medium |
| Subject | Pod |
| Default action | Audit |
| Rules | `require-sha256-digest` |

## Standards mapping

- Supply chain best practice: immutable image references
- SLSA and Sigstore guidance: deploy images by digest

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/require-image-digest/require-image-digest.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy require-image-digest --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/require-image-digest
```

`tests/require-image-digest/violating.yaml` contains resources the policy must reject, and `tests/require-image-digest/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
