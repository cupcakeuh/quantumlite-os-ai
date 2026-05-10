FROM ubuntu:22.04

# Install tools needed to build a Linux ISO
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y \
    debootstrap \
    squashfs-tools \
    xorriso \
    grub-pc-bin \
    grub-efi-amd64-bin \
    mtools \
    dosfstools \
    git \
    wget \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace

# Copy build scripts
COPY build_iso.sh /workspace/build_iso.sh
COPY chroot_setup.sh /workspace/chroot_setup.sh

# Give execution permissions
RUN chmod +x /workspace/build_iso.sh /workspace/chroot_setup.sh

# Entrypoint is the build script
CMD ["/workspace/build_iso.sh"]
