"""
==========================================================
Privacy-Preserving Lung Disease Detection
Configuration File

Author : Final Year CSE Project
Python : 3.11
==========================================================
"""

from pathlib import Path
import logging
import os

# ==========================================================
# Project Directories
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent

DATASET_DIR = BASE_DIR / "dataset"
MODELS_DIR = BASE_DIR / "models"
REPORTS_DIR = BASE_DIR / "reports"
STATIC_DIR = BASE_DIR / "static"
TEMPLATES_DIR = BASE_DIR / "templates"
LOGS_DIR = BASE_DIR / "logs"

# Create folders automatically if they don't exist
for folder in [
    DATASET_DIR,
    MODELS_DIR,
    REPORTS_DIR,
    STATIC_DIR,
    TEMPLATES_DIR,
    LOGS_DIR,
]:
    folder.mkdir(parents=True, exist_ok=True)

# ==========================================================
# Database
# ==========================================================

DATABASE_NAME = "lung_disease.db"
DATABASE_PATH = BASE_DIR / DATABASE_NAME

# ==========================================================
# Model
# ==========================================================

MODEL_NAME = "lung_cnn.keras"
MODEL_PATH = MODELS_DIR / MODEL_NAME

# ==========================================================
# Image Settings
# ==========================================================

IMAGE_WIDTH = 224
IMAGE_HEIGHT = 224
IMAGE_CHANNELS = 3

INPUT_SHAPE = (
    IMAGE_HEIGHT,
    IMAGE_WIDTH,
    IMAGE_CHANNELS,
)

# ==========================================================
# Dataset Classes
# ==========================================================

CLASS_NAMES = [
    "Normal",
    "Pneumonia",
    "Tuberculosis",
    "COVID-19",
    "Lung Cancer",
]

NUM_CLASSES = len(CLASS_NAMES)

# ==========================================================
# Training Configuration
# ==========================================================

BATCH_SIZE = 32
EPOCHS = 15

LEARNING_RATE = 0.0001

VALIDATION_SPLIT = 0.20

RANDOM_STATE = 42

# ==========================================================
# Federated Learning
# ==========================================================

FL_SERVER_ADDRESS = "127.0.0.1:8080"

NUM_CLIENTS = 3

CLIENT_NAMES = [
    "Hospital_A",
    "Hospital_B",
    "Hospital_C",
]

FEDERATED_ROUNDS = 5

LOCAL_EPOCHS = 2

# ==========================================================
# Upload Configuration
# ==========================================================

ALLOWED_EXTENSIONS = (
    ".jpg",
    ".jpeg",
    ".png",
)

MAX_UPLOAD_SIZE_MB = 10

# ==========================================================
# Streamlit
# ==========================================================

APP_TITLE = "Privacy-Preserving Lung Disease Detection"

APP_ICON = "🫁"

# ==========================================================
# Report Configuration
# ==========================================================

HOSPITAL_NAME = "AI Federated Medical Center"

DOCTOR_NAME = "AI Diagnostic System"

# ==========================================================
# Logging
# ==========================================================

LOG_FILE = LOGS_DIR / "application.log"

LOG_FORMAT = (
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

LOG_LEVEL = logging.INFO

logging.basicConfig(
    level=LOG_LEVEL,
    format=LOG_FORMAT,
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler(),
    ],
)

LOGGER = logging.getLogger("LungDiseaseProject")

# ==========================================================
# Grad-CAM
# ==========================================================

LAST_CONV_LAYER = "conv2d_2"

HEATMAP_ALPHA = 0.4

# ==========================================================
# PDF Report
# ==========================================================

PDF_AUTHOR = "Federated AI Lung Disease Detection"

PDF_TITLE = "Lung Disease Detection Report"

# ==========================================================
# Colors (Dashboard)
# ==========================================================

PRIMARY_COLOR = "#2563EB"

SUCCESS_COLOR = "#16A34A"

WARNING_COLOR = "#EAB308"

DANGER_COLOR = "#DC2626"

# ==========================================================
# Utility Functions
# ==========================================================

def get_client_dataset(client_name: str) -> Path:
    """
    Returns the dataset folder for a federated client.
    """

    return DATASET_DIR / client_name


def get_train_directory(client_name: str) -> Path:
    """
    Returns train directory.
    """

    return DATASET_DIR / client_name / "train"


def get_validation_directory(client_name: str) -> Path:
    """
    Returns validation directory.
    """

    return DATASET_DIR / client_name / "validation"


def get_test_directory(client_name: str) -> Path:
    """
    Returns testing directory.
    """

    return DATASET_DIR / client_name / "test"


def is_valid_image(filename: str) -> bool:
    """
    Validate uploaded image.
    """

    extension = os.path.splitext(filename)[1].lower()

    return extension in ALLOWED_EXTENSIONS


# ==========================================================
# Display Configuration
# ==========================================================

if __name__ == "__main__":

    print("=" * 50)
    print(APP_TITLE)
    print("=" * 50)

    print(f"Base Directory : {BASE_DIR}")
    print(f"Dataset        : {DATASET_DIR}")
    print(f"Models         : {MODELS_DIR}")
    print(f"Reports        : {REPORTS_DIR}")
    print(f"Database       : {DATABASE_PATH}")
    print(f"Image Size     : {IMAGE_WIDTH} x {IMAGE_HEIGHT}")
    print(f"Classes        : {CLASS_NAMES}")
    print(f"FL Clients     : {CLIENT_NAMES}")
    print(f"FL Rounds      : {FEDERATED_ROUNDS}")
    print("=" * 50)