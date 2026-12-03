# Top-level PyInfra deploy: runs for every host in the inventory.
#
#   pyinfra @local deploy.py         # this machine, no SSH
#   pyinfra eacs.io deploy.py        # remote machine over SSH
#   pyinfra eacs.io deploy.py --dry  # preview without applying

from pyinfra import host, local, logger
from pyinfra.facts.files import File

# Per-user dotfiles: safe anywhere egnor has a home directory.
local.include("unix-user/setup.py")

# System changes only happen if the /etc/egnor-managed file is present.
MANAGED_MARKER = "/etc/egnor-managed"
if host.get_fact(File, path=MANAGED_MARKER):
    local.include("certbot/setup.py")
    local.include("dns/setup.py")
    local.include("mosquitto/setup.py")
    local.include("netdata/setup.py")
    local.include("nginx/setup.py")
    local.include("opendkim/setup.py")
    local.include("unix-system/setup.py")

    local.include("postsrsd/setup.py")  # must come before postfix
    local.include("postfix/setup.py")
else:
    logger.warning(
        f"{host.name}: no {MANAGED_MARKER}, so dotfiles only "
        f"(system areas skipped)"
    )
