# Environment Setup — Day 1

## Tools installed

- **pyenv**: manages Python versions (~/.pyenv/versions/)
- **Miniconda**: environment & package manager (~/miniconda3/)

## Syntax for Conda

### Create environment

```bash
conda create -n <name> python=<version> <other-packages> -y # optional yes
```

### Active environment

```bash
conda activate <name>
```

### Deactivate environment

```bash
conda deactivate
```

## Key locations

| Component           | Path                      |
| ------------------- | ------------------------- |
| System Python 3.14  | /usr/bin/python3          |
| pyenv Python 3.11.9 | ~/.pyenv/versions/3.11.9/ |
| Conda envs          | ~/miniconda3/envs/        |
| Conda package cache | ~/miniconda3/pkgs/        |

## Troubleshooting learned

- Conda requires ToS acceptance for default channels
- SSH works better than HTTPS from Iran
