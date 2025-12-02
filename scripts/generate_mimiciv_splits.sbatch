#!/bin/bash
#SBATCH --time=5-00:00:00
#SBATCH --job-name=gen_mic_split
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --gpus-per-task=2
#SBATCH --output=logs/sbatch/generate_mimiciv_splits/try.%j
#SBATCH --mem=64G
#SBATCH --partition=gpu


# Load necessary modules (adjust as needed for your system)
ml miniconda3
ml cuda/11.8

# echo running conda init
# conda init 
# echo ran conda init

source ~/.bashrc
# Activate a specific conda environment 
conda activate $kdd_proj_mcr_env

python prepare_data/generate_mimiciv_splits.py