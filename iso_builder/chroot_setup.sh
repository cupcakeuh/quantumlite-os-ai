#!/bin/bash
set -e

export DEBIAN_FRONTEND=noninteractive

echo "[Chroot] Setting up APT repositories..."
cat <<EOF > /etc/apt/sources.list
deb http://archive.ubuntu.com/ubuntu/ jammy main restricted universe multiverse
deb http://security.ubuntu.com/ubuntu/ jammy-security main restricted universe multiverse
deb http://archive.ubuntu.com/ubuntu/ jammy-updates main restricted universe multiverse
EOF

apt-get update

echo "[Chroot] Installing Linux Kernel and Base Utilities..."
apt-get install -y linux-image-generic casper initramfs-tools systemd-sysv sudo vim nano net-tools curl wget

echo "[Chroot] Installing GUI and Desktop Environment..."
apt-get install -y xorg lightdm openbox

echo "[Chroot] Installing AI & Developer Dependencies..."
apt-get install -y python3 python3-pip nodejs npm nginx

echo "[Chroot] Creating default user..."
useradd -m -s /bin/bash quantum
echo "quantum:quantum" | chpasswd
usermod -aG sudo quantum

echo "[Chroot] Cleaning up..."
apt-get autoremove -y
apt-get clean
rm -rf /tmp/* /var/tmp/* /var/lib/apt/lists/*

echo "[Chroot] QuantumLite OS base layer ready!"
