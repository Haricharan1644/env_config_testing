from enum import Enum

class EnvironmentsEnum(str, Enum):
    DEV = "dev"
    STAGE = "stage"
    PROD = "prod"
