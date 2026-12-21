#!/usr/bin/python3
"""Fabric script that creates and distributes an archive to the web servers."""
import os
from datetime import datetime
from fabric.api import env, local, put, run, settings

env.hosts = env.hosts or ['3.83.48.135', '54.144.15.192']


def do_pack():
    """Create versions/web_static_<timestamp>.tgz from web_static."""
    stamp = datetime.now().strftime("%Y%m%d%H%M%S")
    path = "versions/web_static_{}.tgz".format(stamp)
    with settings(warn_only=True):
        if local("mkdir -p versions").failed:
            return None
        result = local("tar -cvzf {} web_static".format(path))
    if result.failed:
        return None
    return path


def do_deploy(archive_path):
    """Deploy archive_path to every host in env.hosts."""
    if not os.path.isfile(archive_path):
        return False

    filename = os.path.basename(archive_path)
    name = filename.split(".")[0]
    release = "/data/web_static/releases/{}".format(name)

    with settings(warn_only=True):
        if put(archive_path, "/tmp/{}".format(filename)).failed:
            return False
        steps = [
            "rm -rf {}".format(release),
            "mkdir -p {}/".format(release),
            "tar -xzf /tmp/{} -C {}/".format(filename, release),
            "rm /tmp/{}".format(filename),
            "if [ -d {r}/web_static ]; then mv {r}/web_static/* {r}/ && "
            "rm -rf {r}/web_static; fi".format(r=release),
            "rm -rf /data/web_static/current",
            "ln -s {}/ /data/web_static/current".format(release),
        ]
        for step in steps:
            if run(step).failed:
                return False

    print("New version deployed!")
    return True


def deploy():
    """Pack web_static, then deploy the new archive."""
    archive_path = do_pack()
    if archive_path is None:
        return False
    return do_deploy(archive_path)
