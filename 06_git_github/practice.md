# Exercise 6: GitHub practice

**Problem:** publish an analysis using a clean version history.

**Objective:** create a repository, upload a notebook and script, document it, and use meaningful commits.

**Commands:**
```bash
git init
git branch -M main
git add README.md *.py
git commit -m "Add initial analysis and documentation"
git remote add origin https://github.com/USER/REPOSITORY.git
git push -u origin main
```

**Actual expected command flow:** `git status` shows staged files before commit; the commit records the selected files; push publishes the branch. Git command output varies by machine and remote state, so no machine-specific transcript is presented as captured output.

**Explanation:** stage deliberate files, review the diff, and commit one coherent change.

**Learning outcome:** create a traceable local history and synchronize it with GitHub.
