"""Fixed licensing values for this application (section 2 of the license integration spec).

Fill APP_ID and PUBLIC_KEY_B64 with the values shown for this application in the licensing panel
before building a release. The public key is compiled into the application; a private key must
NEVER be placed in this project.
The build script can also inject them from the environment (LIC_APP_ID, LIC_PUBLIC_KEY, LIC_CHECK_DAYS,
LIC_REQUEST_AGE_DAYS) - see packaging/build_windows.bat.
"""

BASE_URL = "https://hive.gbtechcorp.com"
API_BASE = BASE_URL + "/api/v1"

APP_ID = "REPLACE_WITH_APP_ID"
PUBLIC_KEY_B64 = "REPLACE_WITH_BASE64_ED25519_PUBLIC_KEY"   # 32 bytes, base64
CHECK_DAYS = 7               # online re-check interval / offline grace (days)
REQUEST_AGE_DAYS = 7         # activation request code validity (days)
LICENSE_MODEL = "standalone"  # this application has no feature plans
APP_DIR_NAME = "gdtrack"      # per-user app-data folder name (no brand names)
