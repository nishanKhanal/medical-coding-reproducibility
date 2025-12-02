#!/bin/bash
#SBATCH --time=5-00:00:00
#SBATCH --job-name=t-medembed
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --gpus-per-task=2
#SBATCH --output=logs/sbatch/train/icd10/plm_icd_medembed/try_full.%j
#SBATCH --mem=64G
#SBATCH --partition=gpu


# Load necessary modules (adjust as needed for your system)
ml miniconda3
ml cuda/11.8

# echo running conda init
# conda init 
# echo ran conda init

source ~/.bashrc

export WANDB_API_KEY=$MY_WANDB_API_KEY

# Activate a specific conda environment 
conda activate $kdd_proj_mcr_env

python main.py experiment=mimiciv_icd10/plm_icd_medembed gpu=0