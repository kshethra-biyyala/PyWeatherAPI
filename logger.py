"""
1.Creates log folder automatically.
2.Creates log file.
3.Writes successful operations.
4.Writes error messages.
"""

import os
import logging

# Create Logs Folder

LOG_FOLDER = "logs"

if not os.path.exists(LOG_FOLDER):
    os.makedirs(LOG_FOLDER)

LOG_FILE = os.path.join(LOG_FOLDER, "api.log")

# Logger Configuration

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Logging Functions

def write_log(message):
    #Writes an information message to the log file.
    logging.info(message)


def write_error(message):
    #Writes an error message to the log file.
    logging.error(message)