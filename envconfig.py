import os
from dotenv import load_dotenv
from enums import EnvironmentsEnum

def load_env_config():
    # Read the 'env' variable from system environment or default to 'dev'
    env_value = os.environ.get("env", EnvironmentsEnum.DEV.value)
    print(env_value)

    env_file_map = {
        EnvironmentsEnum.DEV.value: ".env_dev",
        EnvironmentsEnum.STAGE.value: ".env_stage",
        EnvironmentsEnum.PROD.value: ".env_prod",
    }

    env_file = env_file_map.get(env_value, ".env_dev")

    # Load the corresponding .env file
    load_dotenv(env_file)

    # Store ENV in environment variables for app reference
    os.environ["ENV"] = env_value
