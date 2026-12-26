---
name: remmap-kyverno-policies
description: Review, test, and roll out the RemMap Kyverno Kubernetes security policy pack (19 ClusterPolicy resources aligned with Pod Security Standards and CIS Kubernetes Benchmark guidance, plus supply-chain, RBAC, and AI agent workload policies) in Audit mode first, then enforce.
license: MIT
---

# RemMap Kyverno Policies skill

Use this skill when an agent needs to assess or harden Kubernetes workload admission using the RemMap Kyverno policy pack.

## Inputs

- A cluster with Kyverno installed (releases up to v1.19 execute \`kyverno.io/v1\` ClusterPolicy resources; v1.20 and later do not).
- \`kubectl\` access with permission to read workloads and manage \`clusterpolicies\` and policy reports.
- Optional: Kyverno CLI v1.19.x for offline tests.

## Procedure

1. **Check compatibility.** Confirm the Kyverno version. If the cluster runs Kyverno v1.20 or later, stop and report that this pack's \`ClusterPolicy\` resources are not executed there.
2. **Validate the pack locally.**
   \`\`\`shell
   python3 scripts/validate.py
   kyverno test tests --require-tests
   \`\`\`
   Continue only if both commands pass.
3. **Install in Audit mode.** Apply the policies unchanged. They default to \`validationFailureAction: Audit\`.
   \`\`\`shell
   for d in disallow-privileged-containers disallow-host-namespaces disallow-host-path require-run-as-nonroot disallow-privilege-escalation drop-all-capabilities require-readonly-rootfs disallow-latest-tag require-resource-limits restrict-seccomp-profile disallow-default-namespace disallow-docker-socket-mount require-image-digest disallow-hardcoded-ai-cloud-secrets disallow-automount-service-account-token restrict-cluster-admin-binding restrict-wildcard-rbac require-ai-agent-imds-isolation require-sbom-provenance-annotation; do
     kubectl apply -f "$d/$d.yaml"
   done
   \`\`\`
4. **Review findings.** Wait for background scans, then read reports:
   \`\`\`shell
   kubectl get policyreport -A
   kubectl get clusterpolicyreport
   \`\`\`
   Group failures by policy and namespace. Identify system or infrastructure workloads that legitimately need an exemption.
5. **Plan exemptions.** For each legitimate exception, propose a Kyverno \`PolicyException\` scoped to the specific policy, namespace, and workload. Do not weaken a policy globally to accommodate one workload.
6. **Enforce gradually.** With the cluster owner's approval, switch one policy at a time to \`Enforce\`, starting with high-severity policies such as \`disallow-docker-socket-mount\` and \`disallow-privileged-containers\`:
   \`\`\`shell
   kubectl patch clusterpolicy <policy> --type merge -p '{"spec":{"validationFailureAction":"Enforce"}}'
   \`\`\`
7. **Verify.** Confirm new compliant workloads are admitted and known violations are rejected, and report the before/after violation counts.

## Safety rules

- Never switch policies to \`Enforce\` without reviewing Audit results first.
- Never delete or modify workloads to make them pass; report the required manifest changes instead.
- Do not apply this pack to clusters where the operator has not authorized admission policy changes.

## Output

A short report listing: Kyverno version, policies installed, violations per policy and namespace, proposed exemptions, enforcement status, and remaining remediation items.
