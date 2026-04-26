import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s | %(message)s"
)

def log_interaction(user_input: str, response: str, success: bool = True):
    """Log each user interaction to app.log"""
    logging.info(f"SUCCESS={success} | INPUT: {user_input[:80]} | RESPONSE: {response[:100]}")

def log_error(error_message: str):
    """Log errors to app.log"""
    logging.error(f"ERROR: {error_message}")