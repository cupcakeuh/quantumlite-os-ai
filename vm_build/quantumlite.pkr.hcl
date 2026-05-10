packer {
  required_plugins {
    vmware = {
      version = "~> 1.0"
      source  = "github.com/hashicorp/vmware"
    }
  }
}

source "vmware-iso" "quantumlite" {
  iso_url          = "https://releases.ubuntu.com/22.04.3/ubuntu-22.04.3-live-server-amd64.iso"
  iso_checksum     = "a4acfda10b18da50e2ec50ccaf860d7f20b389df8765611142305c0e911d16fd"
  ssh_username     = "ubuntu"
  ssh_password     = "ubuntu"
  ssh_timeout      = "30m"
  vm_name          = "QuantumLite-AI"
  guest_os_type    = "ubuntu64Guest"
  disk_size        = 20480
  memory           = 4096
  cpus             = 2
  headless         = false

  # Preseed / Autoinstall config for Ubuntu 22.04
  http_directory   = "http"
  boot_command     = [
    "c",
    "linux /casper/vmlinuz --- autoinstall ds=nocloud-net;s=http://{{ .HTTPIP }}:{{ .HTTPPort }}/ ",
    "<enter><wait>",
    "initrd /casper/initrd<enter><wait>",
    "boot<enter>"
  ]
}

build {
  sources = ["source.vmware-iso.quantumlite"]

  # Upload the source code into the VM
  provisioner "file" {
    source      = "../backend"
    destination = "/tmp/backend"
  }

  provisioner "file" {
    source      = "../frontend"
    destination = "/tmp/frontend"
  }

  provisioner "file" {
    source      = "setup.sh"
    destination = "/tmp/setup.sh"
  }

  provisioner "file" {
    source      = "quantumlite-backend.service"
    destination = "/tmp/quantumlite-backend.service"
  }

  # Execute the setup script
  provisioner "shell" {
    inline = [
      "chmod +x /tmp/setup.sh",
      "sudo /tmp/setup.sh"
    ]
  }
}
