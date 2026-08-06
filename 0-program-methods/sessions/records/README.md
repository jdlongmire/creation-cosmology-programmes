# Session records — Charter Appendix B item 4

Gateway request/response records for each convened session, written by
[`../../ops/session_dispatch.py`](../../ops/session_dispatch.py). These back the Decision
Log's audit trail: for any ratified decision, the record shows which draft each deliverable
was actually working from, which model produced it, and which provider served it.

## What is committed and what is not

This repository is **public**, and Charter Rule 8 (as re-scoped in charter-v0.3.3) makes
**unpublished CANDIDATE output and pre-ratification deliberation the protected material**.
Committing raw deliverables here would publish precisely what that rule protects. So the
record splits:

| File | Committed | Contents |
|---|---|---|
| `manifest.json` | **yes** | per call: draft name and digest, model, provider block, provider that actually served it, token usage, request and response digests, any pin violation |
| `*.full.json` | no | the complete exchange including the response body |
| `*.CANDIDATE.md` | no | the deliverable prose |
| `*.DRYRUN.request.md` | no | exactly what a dry run would have sent |

The manifest is the audit trail item 4 asks for, and it carries no candidate prose. The
response digest is what makes it an audit trail rather than a log: it proves a specific
deliverable existed at dispatch time and has not been altered since, without publishing it.

**Ratified text reaches the public record by being promoted into the draft.** That is what
ratification is. A candidate that was never ratified does not belong in a public repository,
and the way to read one is to read the local record on the human lead's machine.

## Dry runs leave no manifest

A dry run writes only the gitignored request files. Nothing was sent, so there is nothing
to attest to, and a committed audit trail populated with runs that never happened is worse
than no trail at all.
