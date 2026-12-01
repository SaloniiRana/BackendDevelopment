import os

print("=== Environment Configuration Check ===")
print("APP_ENV:", os.getenv("APP_ENV", "local"))
print("PORT:", os.getenv("PORT", "8000"))
print("DATABASE_URL set:", bool(os.getenv("DATABASE_URL")))
