# Require SBOM Provenance Annotation

Incident response and vulnerability triage depend on knowing where an image came from and what it contains. This policy requires production workloads to carry a provenance annotation, either remmap.com/sbom-ref pointing to the SBOM for the deployed images or org.opencontainers.image.source pointing to the source repository. A workload is treated as production when it is labeled remmap.com/environment=production or environment=production. Workloads without a production label are not checked. The policy ships in Audit mode so teams can add annotations before enforcing it.

| Field | Value |
|---|---|
| Policy | `require-sbom-provenance-annotation` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Supply Chain Security |
| Severity | low |
| Subject | Pod |
| Default action | Audit |
| Rules | `require-sbom-provenance` |

## Standards mapping

- Supply chain best practice: record SBOM and source provenance for deployed workloads

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/require-sbom-provenance-annotation/require-sbom-provenance-annotation.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy require-sbom-provenance-annotation --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/require-sbom-provenance-annotation
```

`tests/require-sbom-provenance-annotation/violating.yaml` contains resources the policy must reject, and `tests/require-sbom-provenance-annotation/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
