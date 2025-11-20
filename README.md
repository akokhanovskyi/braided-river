# Braided River

An opinionated Git branching and semantic versioning model for people who don't want to reinvent a wheel.

[![Braided River](https://img.shields.io/badge/versioning-Braided_River-blue)](https://github.com/akokhanovskyi/braided-river)
[![Build](https://github.com/akokhanovskyi/braided-river/actions/workflows/build.yml/badge.svg)](https://github.com/akokhanovskyi/braided-river/actions/workflows/build.yml)


## Selling points

1. Simple
2. Universal
3. [SemVer 2.0.0](https://semver.org/spec/v2.0.0.html) compatible
4. (Almost) no dependencies: bash, git, one script, and a dream
5. Did we say simple?


## Branching

Bet you've heard something like this before.

1. One trunk (`master` / `main`) branch for the next upcoming release​.
2. Long-lived `release` branches (at least until the end of release support).
3. Development in short lived feature branches​:
   1. Features branch off the trunk.
   2. Bugfixes branch off the oldest targeted release.
4. Protected stable branches.
5. (Optional): squash merges to stable branches to keep history clean. What happens in Vegas, stays in Vegas.


## Versioning

Every healthy revision in your stable branch is a tagged version.
"Healthy" is defined by your CI: we recommend version tagging to be the last step of the pipeline.

To come up with the next version, `version` script finds the nearest previous version and bumps up the patch version.
For full SemVer compliance, future support for [conventional commits](https://www.conventionalcommits.org/) may be added.

`version tag` sets a version tag.

`version --push tag` also pushes it to remote (helpful in CI).

See `version help` for more details.


## Releasing

`version release` on your trunk branch:

1. Creates a release branch as `release/<major>.<minor>`
2. Sets a new version tag at the head of the master with minor version bumped up to initialize tracking development of the next release.

`version --push release` also pushes everything to remote.

This diagram summarizes both versioning and releasing.

```mermaid
---
config:
    theme: 'base'
    gitgraph:
        parallelCommits: true
        showCommitLabel: false
        rotateCommitLabel: false
---
gitGraph :
    commit id: "0" tag: "v1.0.0"
    branch feat-1
    commit id: "2" tag: "v1.0.1"
    branch feat-2
    checkout feat-1
    merge main id: "3"
    checkout main
    merge feat-1 tag: "v1.0.2" id: "4"
    checkout feat-2
    commit id: "5"
    commit id: "6"
    merge main id: "7"
    checkout main
    merge feat-2 tag: "v1.0.3" tag: "v1.1.0" id: "8"

    branch release/1.0
    branch fix-1
    commit id: "9"
    checkout release/1.0
    merge fix-1 tag: "v1.0.4" id: "10"

    checkout main
    commit tag: "v1.1.1" id: "11"
```

When you execute `version release` for `1.0`, it effectively "releases" the state corresponding to `v1.0.3`.
This means versioning begins with the development of a release, not its completion.
A subsequent fix to the `1.0` release branch becomes `v1.0.4`.

Braided River is pragmatic, not [sentimental](https://github.com/dominictarr/sentimental-versioning#readme) and aligns with continuous delivery principles.
You'll soon get used to this.


## Release support

Why do I need release branches?

Well, sometimes you need to support a past release.

1. Determine the oldest release branch that requires a fix.
2. Branch off that release branch and do your magic.
3. Merge the completed fix back into the release branch, prefer squash.
4. Propagate the fix sequentially up through all newer stable branches:
   1. Branch off the head of the next stable branch in sequence
   2. Merge the change from the previous branch onto the new one
   3. Resolve merge conflicts, test failures, etc.
   4. Merge back into the next stable branch, use merge commit for traceability
   5. Rinse and repeat until your fix lands on the trunk.

In case you wonder: yes, you can (almost fully) automate the propagation with some CI spells.


## Getting started

Now we're talking.

1. Adopt the [branching model](#branching).
2. Add `version --push tag` as the last step of your CI pipeline.
   Ensure `bash` and `git` are available on your build environment.
3. Manually create the initial version tag at the tip of your trunk branch (`vX.Y.Z`).
4. Add the Braided River badge to your readme.

   ```text
   [![Braided River](https://img.shields.io/badge/versioning-Braided_River-blue)](https://github.com/akokhanovskyi/braided-river)
   ```


## FAQ

### What technologies are compatible?

Works perfectly with:

- go
- Java
- Python (with some quirks for PyPa local version label compatibility on unstable branches: see `version help`)
- C/C++
- JS (React)
- IaC

Adopted Braided River for some other tech?
Let us know!


### How do I bump a major version?

Manually create a tag at the tip of your trunk (e.g. `v2.0.0`).
Version script will pick it up on the next merge.

With future support for [conventional commits](https://www.conventionalcommits.org/), the version script will likely automate major version bumps based on commit messages.


### How do I set the version in my build artifact?

`version get` gives you the version (even if not yet tagged).
Pass the value to your build system.


### Should I only run `version tag` on stable branches?

You can do run it on feature branches too, it will neither create a tag or report failure.
This is to simplify your pipelines.


### Why is it called Braided River?

Imagine the visual representation of your repository's history, particularly when considering [release support](#release-support).
The propagation of fixes across multiple stable branches creates a pattern reminiscent of a braided river system.
