## Merge conflict resolution

The conflict occurred on line 3 because both branches changed the same `version` field from `1.0.0` to different values: one branch set it to `1.1.0`, while the other set it to `2.0.0`.

The `replicas` and `feature_dark_mode` changes did not conflict because each field was modified on only one branch. Git merged those changes automatically.

I resolved the conflict by keeping `version: 2.0.0`, the higher of the two proposed versions, and preserving the non-conflicting changes from both branches.

Small, focused changes help reduce the risk of merge conflicts by limiting overlapping modifications. When conflicts do occur, they are also easier to understand and resolve.
