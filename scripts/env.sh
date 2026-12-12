# Pinned toolchain for this repo. Sourced by dk.sh, gui.sh, bench.sh and setup.sh.
#
# The image is pinned by its exact digest, so everyone runs the same ngspice, xschem, magic, klayout, netgen, CACE and
# sky130 PDK, whatever ':latest' means on Docker Hub today. To move to a newer image ON PURPOSE:
#   1. docker pull hpretl/iic-osic-tools:<new tag>;  docker image inspect <that> --format '{{index .RepoDigests 0}}'
#   2. put the new digest below, update the release/version notes
#   3. scripts/setup.sh  (runs the bench self-tests), then re-run your key results and compare before trusting them
# To try another image for one command without editing:  IIC_IMAGE_OVERRIDE=hpretl/iic-osic-tools:latest scripts/...
IIC_IMAGE_NAME=hpretl/iic-osic-tools
IIC_IMAGE_DIGEST=sha256:b87b3f1af9ba72d9486466ea777cf4248e96e20d9dba76d67259bc185db3859c
# what that digest contains (asked the binaries, 2026-12-04; the image's /foss/pdks/versions.txt is stale): release
# 2026.09 (built 2026-09-22), ngspice-47, xschem 3.4.8, magic 8.3.684, klayout 0.30.12, CACE 2.11.0,
# open_pdks 1689ac3f2dc763876eaf967227c7dfe831b031ae (sky130A). scripts/setup.sh prints these on every machine.
IIC_IMAGE_RELEASE=2026.09
IIC_IMAGE="${IIC_IMAGE_OVERRIDE:-$IIC_IMAGE_NAME@$IIC_IMAGE_DIGEST}"

# Memory cap for every container started by dk.sh / bench.sh / gui.sh. A simulation that needs more is killed inside
# its container (exit 137) instead of exhausting the WSL VM. Default: half of the machine's RAM. Override: IIC_MEM=6g
if [ -z "$IIC_MEM" ]; then
  IIC_MEM="$(( $(awk '/MemTotal/ {print $2}' /proc/meminfo) / 2 / 1024 ))m"
fi
