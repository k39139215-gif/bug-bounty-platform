# Bug Bounty Sandbox Isolation Architecture

## Sandboxing Security Model
The Bug Bounty Execution Engine isolates user-submitted exploit code inside unprivileged FastAPI ephemeral worker processes.

### Defense-in-Depth Layers
1. **Instruction Filtering**: Static AST inspection blocks forbidden modules (`os`, `sys`, `subprocess`, `socket`).
2. **Resource Quotas**: Hard process limits set via `resource.setrlimit`:
   - CPU Time: Max 2.5 seconds per run
   - Memory RSS: Max 128 MB per invocation
3. **Network Isolation**: Outbound socket calls are disabled by default.
