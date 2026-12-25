# RemMap Kyverno Policies

A production-grade Kyverno policy pack for Kubernetes workload security. It contains 12 \`ClusterPolicy\` resources (\`kyverno.io/v1\`) aligned with the Kubernetes Pod Security Standards (Baseline and Restricted) and CIS Kubernetes Benchmark hardening guidance. Every policy ships with violating and compliant test fixtures that run through the Kyverno CLI.

Maintained by [RemMap](https://remmap.com). MIT licensed.

## Policies

| Policy | Category | What it checks |
|---|---|---|
| [disallow-privileged-containers](disallow-privileged-containers/) | Pod Security Standards (Baseline) | No container, init container, or ephemeral container sets \`securityContext.privileged: true\`. |
| [disallow-host-namespaces](disallow-host-namespaces/) | Pod Security Standards (Baseline) | \`hostNetwork\`, \`hostPID\`, and \`hostIPC\` are unset or \`false\`. |
| [disallow-host-path](disallow-host-path/) | Pod Security Standards (Baseline) | No \`hostPath\` volumes. |
| [require-run-as-nonroot](require-run-as-nonroot/) | Pod Security Standards (Restricted) | \`runAsNonRoot: true\` at Pod level or on every container, and \`runAsUser\` is never \`0\`. |
| [disallow-privilege-escalation](disallow-privilege-escalation/) | Pod Security Standards (Restricted) | \`allowPrivilegeEscalation: false\` on every container. |
| [drop-all-capabilities](drop-all-capabilities/) | Pod Security Standards (Restricted) | Every container drops \`ALL\` capabilities and adds back at most \`NET_BIND_SERVICE\`. |
| [require-readonly-rootfs](require-readonly-rootfs/) | Best Practices | \`readOnlyRootFilesystem: true\` on every container and init container. |
| [disallow-latest-tag](disallow-latest-tag/) | Best Practices | Images use an explicit tag other than \`latest\`, or are pinned by digest. Handles registry ports. |
| [require-resource-limits](require-resource-limits/) | Best Practices | CPU and memory limits on every container and init container. |
| [restrict-seccomp-profile](restrict-seccomp-profile/) | Pod Security Standards (Restricted) | Seccomp profile is \`RuntimeDefault\` or \`Localhost\` at Pod level or on every container. |
| [disallow-default-namespace](disallow-default-namespace/) | Best Practices | Pods and workload controllers are not created in the \`default\` namespace. |
| [disallow-docker-socket-mount](disallow-docker-socket-mount/) | Best Practices | No \`hostPath\` mount of the Docker, containerd, CRI-O, cri-dockerd, or dockershim socket. |

Pod rules are automatically applied to Deployments, DaemonSets, StatefulSets, Jobs, CronJobs, and ReplicaSets through Kyverno autogen. \`disallow-default-namespace\` matches those controllers explicitly.

## Install

Install [Kyverno](https://kyverno.io/docs/installation/) first, then apply the whole pack:

\`\`\`shell
for p in disallow-privileged-containers disallow-host-namespaces disallow-host-path \
         require-run-as-nonroot disallow-privilege-escalation drop-all-capabilities \
         require-readonly-rootfs disallow-latest-tag require-resource-limits \
         restrict-seccomp-profile disallow-default-namespace disallow-docker-socket-mount; do
  kubectl apply -f "https://raw.githubusercontent.com/remmapai/remmap-kyverno-policies/v0.1.0/$p/$p.yaml"
done
\`\`\`

Or clone the repository and apply selected policies:

\`\`\`shell
git clone https://github.com/remmapai/remmap-kyverno-policies.git
kubectl apply -f remmap-kyverno-policies/disallow-privileged-containers/disallow-privileged-containers.yaml
\`\`\`

All policies default to \`validationFailureAction: Audit\`, so violations appear in PolicyReports without blocking workloads. After reviewing reports, switch a policy to enforcement:

\`\`\`shell
kubectl patch clusterpolicy disallow-privileged-containers --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
\`\`\`

Use Kyverno \`PolicyException\` resources to exempt specific workloads, such as node agents that legitimately need host access.

### Kyverno version compatibility

These policies use the \`kyverno.io/v1\` \`ClusterPolicy\` API. Kyverno v1.20 removed execution of \`kyverno.io/v1\` policy types in favor of CEL-based policies (\`policies.kyverno.io\`), so this pack runs on Kyverno releases up to v1.19. Check your Kyverno version with \`helm list -n kyverno\` or \`kubectl get deploy -n kyverno\` before installing.

## Test

\`\`\`shell
pip install pyyaml
python3 scripts/validate.py      # structure, Artifact Hub metadata, fixtures, license, text hygiene
kyverno test tests --require-tests   # 118 CLI test cases across the 12 policies
\`\`\`

Use Kyverno CLI v1.19.x for \`kyverno test\`, because v1.20 and later no longer execute \`ClusterPolicy\` resources.

Each \`tests/<policy>/\` directory contains:

- \`violating.yaml\`: Pods, Deployments, and CronJobs the policy must reject.
- \`compliant.yaml\`: resources the policy must allow.
- \`.kyverno-test/\`: the \`kyverno-test.yaml\` manifest and combined resources used by \`kyverno test\`.

## Repository layout

The repository follows the [Artifact Hub Kyverno policies repository format](https://artifacthub.io/docs/topics/repositories/kyverno-policies/):

\`\`\`
.
├── artifacthub-repo.yml
├── <policy-name>/
│   ├── <policy-name>.yaml      # ClusterPolicy
│   ├── artifacthub-pkg.yml     # Artifact Hub package metadata
│   └── README.md
├── tests/<policy-name>/        # fixtures and kyverno CLI tests
└── scripts/validate.py
\`\`\`

## Agents and automation

[SKILL.md](SKILL.md) describes how an AI agent or automation pipeline can review, test, and roll out this pack safely.

## License

MIT. Copyright (c) 2026 RemMap. See [LICENSE](LICENSE).
