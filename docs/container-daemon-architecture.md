# Container daemon architecture and protocol

This overview describes the Linux agent at mytop-containers revision `49c8358627d4c6d9093f3c6156f29561f4930ea8`. The [daemon README][readme] covers service setup and inventory configuration.

## Service and provider boundaries

The agent runs in the user's session, with a Unix-domain socket in a private runtime directory. It uses kernel peer credentials to check the connecting user. The [service unit][unit] defines the managed endpoint and process lifecycle, while [the agent entry point][main] handles socket setup, requests and replies.

The [compartment catalog][catalog] persists workload definitions. The [running inventory][inventory] associates compartment IDs with the active provider bindings. The lifecycle dispatcher routes a compartment operation through the provider for that binding. The [concurrency tests][concurrency] exercise independent workloads, isolation of provider failures and preservation of the active inventory when a reload cannot construct a provider.

## Client compatibility

The agent handles line-based requests over the socket. An unprefixed request uses protocol 1. [Client negotiation][negotiation] accepts declared versions through protocol 2, and the hello reply reports the agent's supported protocol and backend kinds. The agent omits integrated-container entries and group fields from the protocol 1 inventory view to preserve compatibility with strict older clients. [Negotiation tests][negotiation-tests] cover the request parser and version-dependent views.

The shared [hello response type][hello] lives in `engine-contract`. The Linux agent selects and runs the provider, so clients can share the response model without depending on Linux provider code. See the [component README][readme] and [agent entry point][main].

## Runtime acceptance

The negotiation and concurrency tests describe the expected software behavior at this revision. The [Fedora 45 acceptance runbook][runbook] defines the separate live Podman and libvirt checks. Runtime acceptance requires results from the maintainer's designated environment for the exact revision and package set.

[readme]: https://github.com/mytop-project/mytop-containers/blob/49c8358627d4c6d9093f3c6156f29561f4930ea8/README.md
[unit]: https://github.com/mytop-project/mytop-containers/blob/49c8358627d4c6d9093f3c6156f29561f4930ea8/container-agent/src/dist/share/systemd/user/mytop-container-agent.service
[main]: https://github.com/mytop-project/mytop-containers/blob/49c8358627d4c6d9093f3c6156f29561f4930ea8/container-agent/src/main/kotlin/dev/droidtop/shared/containers/agent/Main.kt
[catalog]: https://github.com/mytop-project/mytop-containers/blob/49c8358627d4c6d9093f3c6156f29561f4930ea8/container-agent/src/main/kotlin/dev/droidtop/shared/containers/agent/CompartmentCatalog.kt
[inventory]: https://github.com/mytop-project/mytop-containers/blob/49c8358627d4c6d9093f3c6156f29561f4930ea8/container-agent/src/main/kotlin/dev/droidtop/shared/containers/agent/RunningInventory.kt
[concurrency]: https://github.com/mytop-project/mytop-containers/blob/49c8358627d4c6d9093f3c6156f29561f4930ea8/container-agent/src/test/kotlin/dev/droidtop/shared/containers/agent/ConcurrentWorkloadsTest.kt
[negotiation]: https://github.com/mytop-project/mytop-containers/blob/49c8358627d4c6d9093f3c6156f29561f4930ea8/container-agent/src/main/kotlin/dev/droidtop/shared/containers/agent/ClientNegotiation.kt
[negotiation-tests]: https://github.com/mytop-project/mytop-containers/blob/49c8358627d4c6d9093f3c6156f29561f4930ea8/container-agent/src/test/kotlin/dev/droidtop/shared/containers/agent/ClientNegotiationTest.kt
[hello]: https://github.com/mytop-project/mytop-containers/blob/49c8358627d4c6d9093f3c6156f29561f4930ea8/engine-contract/src/main/kotlin/dev/droidtop/shared/containers/engine/DaemonHello.kt
[runbook]: https://github.com/mytop-project/mytop-containers/blob/49c8358627d4c6d9093f3c6156f29561f4930ea8/docs/985-acceptance-runbook.md
