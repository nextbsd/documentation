#!/bin/sh
# Run NextBSD Desktop on FreeBSD/amd64. See source/freebsd-bhyve.md.
set -eu
umask 077

die() {
    echo "$*" >&2
    exit 1
}

[ "$#" = 1 ] || die "Usage: $0 desktop.iso | --disk"
[ "$(uname -sm)" = "FreeBSD amd64" ] || die "Use FreeBSD on amd64."
[ "$(id -u)" != 0 ] || die "Run as yourself. The script uses sudo for bhyve."

src=${SRCTOP:-/usr/src}
cpus=${CPUS:-4}
memory=${MEMORY_GB:-4}
size=${DISK_GB:-64}
for n in "$cpus" "$memory" "$size"; do
    case "$n" in
        0*|*[!0-9]*|??????*) die "Use positive whole numbers for CPUS, MEMORY_GB and DISK_GB." ;;
    esac
done
[ "$size" -ge 32 ] || die "NextBSD needs at least 32 GiB of disk space."

# Pick one output, not the bounding box of all the monitors.
display_size() {
    xrandr --current 2>/dev/null | awk '
        $2 == "connected" {
            for (i = 3; i <= NF; i++)
                if ($i ~ /^[0-9]+x[0-9]+[+-]/) {
                    split($i, mode, /[+-]/)
                    if (!first) first = mode[1]
                    if ($3 == "primary") primary = mode[1]
                }
        }
        END { print primary ? primary : first }'
}

valid_size() {
    case "$1" in *[!0-9x]*) return 1 ;; esac
    echo "$1" | grep -Eq '^[1-9][0-9]{2,3}x[1-9][0-9]{2,3}$' &&
        [ "${1%x*}" -ge 640 ] && [ "${1%x*}" -le 3840 ] &&
        [ "${1#*x}" -ge 480 ] && [ "${1#*x}" -le 2160 ]
}

if [ -z "${RESOLUTION:-}" ]; then
    RESOLUTION=$(display_size)
    valid_size "$RESOLUTION" || RESOLUTION=1280x800
fi
valid_size "$RESOLUTION" || die "Use RESOLUTION=WIDTHxHEIGHT from 640x480 to 3840x2160."

vm=nextbsd-demo
disk=./nextbsd-demo.img
firmware=/usr/local/share/uefi-firmware/BHYVE_UEFI.fd
[ ! -e "/dev/vmm/$vm" ] || die "$vm already exists."
[ -r "$firmware" ] || die "Install edk2-bhyve first."
[ -f "$src/usr.sbin/bhyve/pci_fbuf.c" ] || die "Install matching FreeBSD sources in /usr/src."
[ -x /usr/libexec/bhyve-slirp-helper ] || die "This example needs bhyve with slirp."
[ ! -L "$disk" ] || die "$disk is a symbolic link."
case "$1" in
    --disk)
        [ -s "$disk" ] && [ -f "$disk" ] || die "No disk here. Start with the ISO first."
        set --
        ;;
    *.iso)
        [ -f "$1" ] && [ -r "$1" ] || die "Can't read $1."
        case "$1" in *,*) die "Use an ISO path without commas." ;; esac
        [ ! -e "$disk" ] || die "$disk exists. Use --disk or start in a new folder."
        set -- -s "6,ahci-cd,$1"
        ;;
    *) die "Usage: $0 desktop.iso | --disk" ;;
esac

# Build as the calling user. Only pci_fbuf.c changes.
work=$(mktemp -d ./bhyve.XXXXXXXX)
trap 'rm -rf "$work"' EXIT
echo "$cpus CPUs, $memory GiB RAM, $RESOLUTION"
mkdir "$work/usr.sbin"
ln -s "$src/contrib" "$work/contrib"
cp -R "$src/usr.sbin/bhyve" "$work/usr.sbin/"
build=$work/usr.sbin/bhyve
patch -s -f -F 0 "$build/pci_fbuf.c" < "$(dirname "$0")/bochs.patch"
make -s -m "$src/share/mk" -m /usr/share/mk -C "$build" -j4 SRCTOP="$src" bhyve

sudo kldload -n vmm
if [ "$#" -gt 0 ]; then
    (set -C; : > "$disk")
    truncate -s "${size}G" "$disk"
fi
echo "Connect a VNC viewer to 127.0.0.1 port 5901."
status=0
sudo "$build/bhyve" -AHPwD -c "$cpus" -m "${memory}G" \
    -s 0,hostbridge -s "3,ahci-hd,$disk" "$@" -s 4,e1000,slirp,open \
    -s 5,virtio-rnd -s "27,fbuf,tcp=127.0.0.1:5901,w=${RESOLUTION%x*},h=${RESOLUTION#*x}" \
    -s 28,bochs -s 30,xhci,tablet -s 31,lpc -l "bootrom,$firmware" \
    "$vm" || status=$?
# bhyve returns 1 on power off. A reset leaves the VM in the kernel.
case "$status" in
    0) sudo bhyvectl --vm="$vm" --destroy ;;
    1) [ ! -e "/dev/vmm/$vm" ] || exit 1 ;;
    *) exit "$status" ;;
esac
