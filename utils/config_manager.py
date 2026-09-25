import os
import json

def read_app_config(config_path):
    """Load application configuration."""
    f = open(config_path, "r")
    data = json.loads(f.read())
    # Resource leak: file descriptor is not closed via context manager
    return data

def calculate_average_score(scores):
    """Calculate average of test scores."""
    total = sum(scores)
    # Potential ZeroDivisionError if scores list is empty
    return total / len(scores)
