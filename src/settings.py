from omegaconf import OmegaConf

PAD_TOKEN = "<PAD>"
UNKNOWN_TOKEN = "<UNK>"

ID_COLUMN = "_id"
TEXT_COLUMN = "text"
TARGET_COLUMN = "target"
SUBJECT_ID_COLUMN = "subject_id"

DOWNLOAD_DIRECTORY_MIMICIII = (
    "/mnt/projects/zhuangyo_project/hope_project_data/mimic/mimic-iii/physionet.org/files/mimiciii/1.4"  # Path to the MIMIC-III data. Example: ~/mimiciii/1.4
)
# DOWNLOAD_DIRECTORY_MIMICIV = "path/to/mimiciv"  # Path to the MIMIC-IV data. Example: ~/physionet.org/files/mimiciv/2.2
# DOWNLOAD_DIRECTORY_MIMICIV_NOTE = "path/to/mimiciv-note"  # Path to the MIMIC-IV-Note data. Example: ~/physionet.org/files/mimic-iv-note/2.2
# DOWNLOAD_DIRECTORY_MIMICIV_NOTE = "/mnt/projects/zhuangyo_project/khanalni/kdd_project/outputData/notes_processed/notes.txt"

DOWNLOAD_DIRECTORY_MIMICIV = "/mnt/projects/zhuangyo_project/hope_project_data/mimic/mimic-iv/physionet.org/files/mimiciv/3.1"
DOWNLOAD_DIRECTORY_MIMICIV_NOTE = "/mnt/projects/zhuangyo_project/hope_project_data/mimic/mimic-iv-note/physionet.org/files/mimic-iv-note/2.2"

# For testing purposes, we can use smaller datasets
# DOWNLOAD_DIRECTORY_MIMICIV = "/mnt/projects/zhuangyo_project/hope_project_data/mimic/mimic-iv/physionet.org/files/mimiciv/3.1/subset"
# DOWNLOAD_DIRECTORY_MIMICIV_NOTE = "/mnt/projects/zhuangyo_project/hope_project_data/mimic/mimic-iv-note/physionet.org/files/mimic-iv-note/2.2/subset"

DATA_DIRECTORY_MIMICIII_FULL = OmegaConf.load("configs/data/mimiciii_full.yaml").dir
DATA_DIRECTORY_MIMICIII_50 = OmegaConf.load("configs/data/mimiciii_50.yaml").dir
DATA_DIRECTORY_MIMICIII_CLEAN = OmegaConf.load("configs/data/mimiciii_clean.yaml").dir
DATA_DIRECTORY_MIMICIV_ICD9 = OmegaConf.load("configs/data/mimiciv_icd9.yaml").dir
DATA_DIRECTORY_MIMICIV_ICD10 = OmegaConf.load("configs/data/mimiciv_icd10.yaml").dir

PROJECT = "icd10-labeler" # this variable is used for genersating plots and tables from wandb
EXPERIMENT_DIR = "/mnt/projects/zhuangyo_project/khanalni/kdd_project/medical-coding-reproducibility/files/"  # Path to the experiment directory. Example: ~/experiments
PALETTE = {
    "PLM-ICD": "#E69F00",
    "LAAT": "#009E73",
    "MultiResCNN": "#D55E00",
    "CAML": "#56B4E9",
    "CNN": "#CC79A7",
    "Bi-GRU": "#F5C710",
}
HUE_ORDER = ["PLM-ICD", "LAAT", "MultiResCNN", "CAML", "Bi-GRU", "CNN"]
MODEL_NAMES = {"PLMICD": "PLM-ICD", "VanillaConv": "CNN", "VanillaRNN": "Bi-GRU"}
