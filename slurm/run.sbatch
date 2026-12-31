#!/bin/bash
# Usage (Hemu only): sbatch --export=ALL,TICKET=H-06,CMD="uv run python -m hnu..." slurm/run.sbatch
# Fill the account and partition from ticket H-01. Card types on Hoffman2: A100, H100, H200.
#SBATCH --job-name=hnu
#SBATCH --gres=gpu:1
#SBATCH -C A100
#SBATCH --time=08:00:00
#SBATCH --mem=64G
#SBATCH --cpus-per-task=8
#SBATCH --output=slurm-%j.out
set -euo pipefail
: "${TICKET:?set TICKET}" "${CMD:?set CMD}"
test -z "$(git status --porcelain --untracked-files=no; git status --porcelain -- src scripts configs)" || { echo "Commit first"; exit 1; }
echo "ticket=$TICKET commit=$(git rev-parse HEAD) host=$(hostname)"
nvidia-smi --query-gpu=name,memory.total --format=csv
time bash -c "$CMD"
