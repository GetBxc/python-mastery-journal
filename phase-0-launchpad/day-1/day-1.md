# Day 1 — Environment Setup

**Goal:** Perfect environment, establish workflow.

### What I did

- Installed pyenv, set Python 3.11.9 as global default
- Installed Miniconda for environment & package management
- Created conda environment `main` with Python 3.11, NumPy, Pandas, JupyterLab, FastAPI, Streamlit
- Configured Git (user.name, user.email), initialized repo, set up SSH for GitHub
- Learned conda package caching, environment isolation, and Linux file locations

### Key takeaways

- Conda treats Python as a package — each environment gets its own copy
- Packages are cached in `~/miniconda3/pkgs/` and reused across environments
- SSH is more reliable than HTTPS for GitHub from Iran
- Notes live in Obsidian; code lives in the repo — no duplication

### Environment quick reference

```bash
conda activate main          # activate working environment
conda deactivate             # exit environment
conda create -n <name> ...   # create new environment
conda remove -n <name> --all # delete environment
```
