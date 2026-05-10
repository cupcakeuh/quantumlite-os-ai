#!/bin/bash
set -e

echo "======================================"
echo " Starting QuantumLite AI OS Build..."
echo "======================================"

BUILD_DIR="/workspace/build"
ROOTFS="$BUILD_DIR/chroot"
IMAGE_DIR="$BUILD_DIR/image"
OUTPUT_DIR="/output"

# Cleanup previous builds
rm -rf $BUILD_DIR
mkdir -p $ROOTFS $IMAGE_DIR/casper $IMAGE_DIR/boot/grub

echo ">> Bootstrapping Ubuntu Minimal..."
debootstrap --arch=amd64 --variant=minbase jammy $ROOTFS http://archive.ubuntu.com/ubuntu/

echo ">> Preparing Chroot Environment..."
mount --bind /dev $ROOTFS/dev
mount -t proc proc $ROOTFS/proc
mount -t sysfs sysfs $ROOTFS/sys
mount -t devpts devpts $ROOTFS/dev/pts

echo ">> Copying QuantumLite OS Setup Script..."
cp /workspace/chroot_setup.sh $ROOTFS/root/chroot_setup.sh
chmod +x $ROOTFS/root/chroot_setup.sh

# If you had backend/frontend folders mapped, copy them into the OS here
# cp -r /source_code $ROOTFS/opt/quantumlite

echo ">> Executing Chroot Setup (Installing Packages inside the new OS)..."
chroot $ROOTFS /bin/bash /root/chroot_setup.sh

echo ">> Cleaning up Chroot Environment..."
umount $ROOTFS/dev/pts || true
umount $ROOTFS/sys || true
umount $ROOTFS/proc || true
umount $ROOTFS/dev || true

echo ">> Compressing Root Filesystem into SquashFS (This will take a few minutes)..."
mksquashfs $ROOTFS $IMAGE_DIR/casper/filesystem.squashfs -comp xz -e boot

echo ">> Setting up GRUB Bootloader..."
cp $ROOTFS/boot/vmlinuz-* $IMAGE_DIR/casper/vmlinuz
cp $ROOTFS/boot/initrd.img-* $IMAGE_DIR/casper/initrd

cat <<EOF > $IMAGE_DIR/boot/grub/grub.cfg
set default="0"
set timeout=5

menuentry "Start QuantumLite AI OS (Live)" {
    linux /casper/vmlinuz boot=casper quiet splash ---
    initrd /casper/initrd
}

menuentry "Install QuantumLite AI OS" {
    linux /casper/vmlinuz boot=casper only-ubiquity quiet splash ---
    initrd /casper/initrd
}
EOF

echo ">> Generating Bootable ISO..."
grub-mkrescue -o $OUTPUT_DIR/QuantumLiteOS-x86_64.iso $IMAGE_DIR

echo "======================================"
echo " SUCCESS: ISO GENERATED AT /output/QuantumLiteOS-x86_64.iso "
echo "======================================"
