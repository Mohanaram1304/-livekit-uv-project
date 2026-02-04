from livekit.api import AccessToken, VideoGrants
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Get values from .env
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
LIVEKIT_URL = os.getenv("LIVEKIT_URL")

# Create video grants
grant = VideoGrants(
    room_join=True,
    room="test-room"
)

# Create access token
token = AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
token.identity = "python-user"
token.name = "Python User"
token.grants = grant

# Generate JWT token
jwt_token = token.to_jwt()

print("✅ Token Generated Successfully!")
print("🔑 JWT Token:", jwt_token)
print("🌐 LiveKit URL:", LIVEKIT_URL)








