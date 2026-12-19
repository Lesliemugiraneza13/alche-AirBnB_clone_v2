#!/usr/bin/python3
"""Fabric script that generates a .tgz archive from web_static."""
from datetime import datetime
from fabric.api import local, settings


def do_pack():
    """Create versions/web_static_<timestamp>.tgz from web_static.

    Returns the archive path on success, otherwise None.
    """
    stamp = datetime.now().strftime("%Y%m%d%H%M%S")
    path = "versions/web_static_{}.tgz".format(stamp)
    with settings(warn_only=True):
        if local("mkdir -p versions").failed:
            return None
        result = local("tar -cvzf {} web_static".format(path))
    if result.failed:
        return None
    return path
