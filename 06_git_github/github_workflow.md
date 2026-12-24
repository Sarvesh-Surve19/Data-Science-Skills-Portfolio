# Git and GitHub workflow

1. Create or sign in to a GitHub account and create a repository.
2. Install Git; set `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`.
3. Clone: `git clone https://github.com/USER/REPOSITORY.git`; enter the folder.
4. Create a focused branch: `git switch -c feature/analysis`.
5. Stage and inspect: `git add path/to/files` and `git diff --staged`.
6. Commit a coherent change: `git commit -m "Add monthly sales analysis"`.
7. Push and open a pull request: `git push -u origin feature/analysis`.
8. Merge after review; update main with `git switch main && git pull`.
9. Use a README to state purpose, data provenance, setup, commands, outputs, limitations, and licensing.

Never commit credentials or raw datasets excluded by `.gitignore`. Use specific commit messages describing the change.
