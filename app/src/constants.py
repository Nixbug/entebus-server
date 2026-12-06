"""
Application configuration and constants for EnteBus Server.

This module centralizes environment-based configuration, resource limits,
regular expressions, geometry constraints, timezones, and other constants.

Configuration values can be overridden via environment variables.
"""

from os import environ
from zoneinfo import ZoneInfo

# ---------------------------------------------------------------------------
# Application metadata
# ---------------------------------------------------------------------------
API_TITLE = "Entebus Server"
API_VERSION = "1.0.0"
MODE = environ.get("MODE", "API_SERVER")


# ---------------------------------------------------------------------------
# CORS configuration
# ---------------------------------------------------------------------------
CORS_ORIGINS = [
    origin.strip()
    for origin in environ.get("CORS_ORIGINS", "*").split(",")
    if origin.strip()
]


# ---------------------------------------------------------------------------
# PostgreSQL configuration
# ---------------------------------------------------------------------------
PSQL_DB_DRIVER = environ.get("PSQL_DB_DRIVER", "postgresql")
PSQL_DB_USERNAME = environ.get("PSQL_DB_USERNAME", "postgres")
PSQL_DB_PORT = environ.get("PSQL_DB_PORT", "5432")
PSQL_DB_PASSWORD = environ.get("PSQL_DB_PASSWORD", "password")
PSQL_DB_HOST = environ.get("PSQL_DB_HOST", "localhost")
PSQL_DB_NAME = environ.get("PSQL_DB_NAME", "postgres")


# ---------------------------------------------------------------------------
# OpenObserve configuration
# ---------------------------------------------------------------------------
OPENOBSERVE_PROTOCOL = environ.get("OPENOBSERVE_PROTOCOL", "http")
OPENOBSERVE_HOST = environ.get("OPENOBSERVE_HOST", "localhost")
OPENOBSERVE_PORT = environ.get("OPENOBSERVE_PORT", "5080")
OPENOBSERVE_USERNAME = environ.get("OPENOBSERVE_USERNAME", "admin@entebus.com")
OPENOBSERVE_PASSWORD = environ.get("OPENOBSERVE_PASSWORD", "password")
OPENOBSERVE_ORG = environ.get("OPENOBSERVE_ORG", "nixbug")
OPENOBSERVE_STREAM = environ.get("OPENOBSERVE_STREAM", "entebus-server")
LOGGING_TYPE = environ.get("LOGGING_TYPE", "OPENOBSERVE")


# ---------------------------------------------------------------------------
# Valkey configuration
# ---------------------------------------------------------------------------
VALKEY_HOST = environ.get("VALKEY_HOST", "localhost")
VALKEY_PORT = environ.get("VALKEY_PORT", "6379")
VALKEY_PASSWORD = environ.get("VALKEY_PASSWORD") or None


# ---------------------------------------------------------------------------
# RustFS configuration
# ---------------------------------------------------------------------------
RUSTFS_HOST = environ.get("RUSTFS_HOST", "localhost")
RUSTFS_PORT = environ.get("RUSTFS_PORT", "9000")
RUSTFS_USERNAME = environ.get("RUSTFS_USERNAME", "rustfs")
RUSTFS_PASSWORD = environ.get("RUSTFS_PASSWORD", "password")
RUSTFS_BUCKET = environ.get("RUSTFS_BUCKET", "entebus-development")


# ---------------------------------------------------------------------------
# Resource upper limits
# ---------------------------------------------------------------------------
MAX_EXECUTIVE_TOKENS = 5  # Maximum tokens per executive
MAX_OPERATOR_TOKENS = 5  # Maximum tokens per operator
MAX_VENDOR_TOKENS = 1  # Maximum tokens per vendor
MAX_REFRESH_TOKEN_VALIDITY = (
    7 * 24 * 60 * 60
)  # Refresh token validity (in seconds, 7 days)
MAX_ACCESS_TOKEN_VALIDITY = 1 * 60 * 60  # Access token validity (in seconds, 1 hour)


# ---------------------------------------------------------------------------
# Geometry type constants
# ---------------------------------------------------------------------------
MAX_LANDMARK_AREA = 5 * 1000 * 1000  # 5 km² in m²
MIN_LANDMARK_AREA = 2  # 2 m²
MAX_LANDMARK_UPDATE_DISTANCE = 1000  # 1 km


# ---------------------------------------------------------------------------
# Route/landmarks constraints
# ---------------------------------------------------------------------------
MIN_LANDMARKS_PER_ROUTE = 2  # Minimum number of landmarks per route
MAX_LANDMARKS_PER_ROUTE = 100  # # Maximum number of landmarks per route
MAX_ROUTE_DISTANCE = 10000 * 1000  # Maximum  route length in meters (10000 km)
MAX_STATIONS_PER_LANDMARK = 20  # Maximum number of stations per landmark


# ---------------------------------------------------------------------------
# Service/duty constraints
# ---------------------------------------------------------------------------
SERVICE_START_LEAD_TIME_MINUTES = 60  # Minimum buffer before a service starts
SERVICE_CREATION_LEAD_TIME_DAYS = 1  # Service creation buffer in days
MAX_DUTIES_PER_SERVICE = 50  # Maximum number of duties allowed per service
MAX_PAPER_TICKETS_PER_SERVICE = (
    65536  # Maximum number of paper tickets allowed per service
)


# ---------------------------------------------------------------------------
# Timezone constants
# ---------------------------------------------------------------------------
TMZ_PRIMARY = ZoneInfo("UTC")
TMZ_SECONDARY = ZoneInfo("Asia/Kolkata")


# ---------------------------------------------------------------------------
# MiniRacer constants (for JS execution limits)
# ---------------------------------------------------------------------------
JSX_TIMEOUT_MS = 100  # Timeout for script execution (in milliseconds)
JSX_MAX_MEMORY_BYTES = 68 * 1024  # Max memory size (68 KB)


# ---------------------------------------------------------------------------
# Valkey mutex lock constants
# ---------------------------------------------------------------------------
# Maximum time a lock can be held before it is automatically released (in seconds)
LOCK_TIMEOUT_SECONDS = 10
# Maximum time a client will wait to acquire a lock before giving up (in seconds)
LOCK_MAX_WAIT_SECONDS = 10


# ---------------------------------------------------------------------------
# Fare constants
# ---------------------------------------------------------------------------
DYNAMIC_FARE_VERSION = 1  # Current dynamic fare version


# ---------------------------------------------------------------------------
# Image constants
# ---------------------------------------------------------------------------
MAX_IMAGE_RESOLUTION = 4096  # Maximum allowed width/height in pixels
MIN_IMAGE_RESOLUTION = 16  # Minimum allowed width/height in pixels
MAX_IMAGE_FILE_SIZE = 10 * 1024 * 1024  # Maximum allowed file size in bytes (10 MB)
MIN_IMAGE_FILE_SIZE = 1 * 1024  # Minimum allowed file size in bytes (1 KB)


# ---------------------------------------------------------------------------
# Company constraints
# ---------------------------------------------------------------------------
MAX_ROUTES_PER_COMPANY = 100  # Maximum routes per company
MAX_OPERATORS_PER_COMPANY = 100  # Maximum operators per company
MAX_VENDORS_PER_COMPANY = 100  # Maximum vendors per company
MAX_LOCAL_FARES_PER_COMPANY = 50  # Maximum LOCAL fares per company
MAX_VEHICLES_PER_COMPANY = 100  # Maximum vehicles per company
MAX_TRACES_PER_COMPANY = 100  # Maximum traces per company
MAX_LOCATIONS_PER_TRACE = 65536  # Maximum locations per trace
MAX_LOCATIONS_PER_BATCH = 100  # Maximum locations per batch upload


# ---------------------------------------------------------------------------
# Role constraints (executive/operator/vendor)
# ---------------------------------------------------------------------------
MAX_EXECUTIVE_ROLE = 20
MAX_OPERATOR_ROLE = 20
MAX_VENDOR_ROLE = 20
