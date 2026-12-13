from .config import VERSION, facebook_url

CREATOR = "ZARIF"
FACEBOOK = facebook_url


def verify_branding() -> bool:
    return bool(VERSION and CREATOR and FACEBOOK)
