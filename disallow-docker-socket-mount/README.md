# Disallow Container Runtime Socket Mounts

Mounting a container runtime socket (Docker, containerd, CRI-O, or cri-dockerd) gives a Pod control over the node's container runtime, which is equivalent to root on the node. This policy rejects hostPath volumes that point at any of these sockets.

| Field | Value |
|---|---|
| Policy | `disallow-docker-socket-mount` |
| Kind | `ClusterPolicy` (`kyverno.io/v1`) |
| Category | Best Practices |
| Severity | high |
| Subject | Pod, Volume |
| Default action | Audit |
| Rules | `disallow-runtime-socket` |

## Standards mapping

- Best practice: protect the container runtime socket

## Install

```shell
kubectl apply -f https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.2.0/disallow-docker-socket-mount/disallow-docker-socket-mount.yaml
```

The policy is installed in Audit mode, so violations are reported in PolicyReports without blocking admission. To block violating workloads, change `spec.validationFailureAction` to `Enforce` before applying, or patch it afterwards:

```shell
kubectl patch clusterpolicy disallow-docker-socket-mount --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
```

## Test

```shell
kyverno test tests/disallow-docker-socket-mount
```

`tests/disallow-docker-socket-mount/violating.yaml` contains resources the policy must reject, and `tests/disallow-docker-socket-mount/compliant.yaml` contains resources it must allow. Requires a Kyverno CLI release that still executes `kyverno.io/v1` ClusterPolicy resources (v1.19.x or earlier).

## License

MIT (c) RemMap. See [LICENSE](../LICENSE).
