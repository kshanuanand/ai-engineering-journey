import logging

logging.basicConfig(
    filename="automation.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.debug("Script execution started.")
logging.info("Inventory loaded successfully.")
logging.warning("One server has high CPU.")
logging.error("Failed to connect to OpenStack.")
logging.critical("Provisioning failed.")
