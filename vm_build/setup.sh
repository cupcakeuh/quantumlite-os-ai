#!/bin/bash
set -e

echo "Updating system and installing dependencies..."
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y python3 python3-pip python3-venv curl dirmngr apt-transport-https lsb-release ca-certificates nginx

echo "Installing Node.js..."
curl -sL https://deb.nodesource.com/setup_18.x | bash -
apt-get install -y nodejs

echo "Setting up application directories..."
mkdir -p /opt/quantumlite
cp -r /tmp/backend /opt/quantumlite/backend
cp -r /tmp/frontend /opt/quantumlite/frontend

echo "Setting up Python Backend..."
cd /opt/quantumlite/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install fastapi uvicorn scikit-fuzzy numpy scikit-learn numba

echo "Setting up React Frontend..."
cd /opt/quantumlite/frontend
npm install
npm run build

echo "Configuring Nginx to serve the React frontend..."
cat <<EOF > /etc/nginx/sites-available/quantumlite
server {
    listen 80;
    server_name _;

    root /opt/quantumlite/frontend/dist;
    index index.html;

    location / {
        try_files \$uri \$uri/ /index.html;
    }

    location /api/ {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
    }
}
EOF

ln -s /etc/nginx/sites-available/quantumlite /etc/nginx/sites-enabled/
rm -f /etc/nginx/sites-enabled/default

echo "Installing Systemd service for backend..."
cp /tmp/quantumlite-backend.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable quantumlite-backend
systemctl enable nginx

echo "Cleaning up..."
apt-get clean
rm -rf /tmp/backend /tmp/frontend /tmp/setup.sh /tmp/quantumlite-backend.service

echo "VM Setup Complete! QuantumLite AI will start on boot."
