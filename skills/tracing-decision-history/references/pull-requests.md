# Reasons in pull requests

Needs an authenticated `gh`. Discussion is spread over three places; the first command shows only two.

```bash
gh pr view <n> --comments                                   # body, conversation, review summaries
gh api --paginate repos/<owner>/<repo>/pulls/<n>/comments   # inline review comments
gh api repos/<owner>/<repo>/commits/<sha>/pulls             # pull requests that contain a commit
gh pr list --state all --search '<term>'                    # by text, when the commit gives nothing
```

Inline comments often hold the rejected alternative, even in a pull request that did not introduce
the line.

## When the commit does not lead to its pull request

- **Squash merge:** the commit is new, so match by `(#123)` in its title, then by the same files and a merge
  time close to the commit. Without a number this is an inference; say so.
- **Cherry-pick or backport:** `cherry picked from commit <sha>` in the body, or an equal
  `git show <sha> | git patch-id --stable`. The reason is in the original pull request.
- **Several pull requests for one commit:** the one that first brought it to the branch in question.
- **Revert:** search for `Revert "<title>"` and for a later re-apply before relying on it.
- **None:** the change went in directly. Return to the commit body and its session.
