#!/usr/bin/env python3
"""
Terraform Workspaces Challenge - Visual Dashboard
==================================================
A visual dashboard to see your AWS resources across workspaces.

Usage:
    python dashboard.py           # LocalStack (default)
    python dashboard.py --aws     # Real AWS
"""

import http.server
import socketserver
import json
import subprocess
import argparse
import os

PORT = 8080

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Terraform Workspaces Dashboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            min-height: 100vh;
            padding: 20px;
            color: #fff;
        }
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        h1 {
            text-align: center;
            margin-bottom: 10px;
            font-size: 2.5em;
            background: linear-gradient(90deg, #00d9ff, #00ff88);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .subtitle {
            text-align: center;
            color: #888;
            margin-bottom: 30px;
        }
        .workspace-tabs {
            display: flex;
            justify-content: center;
            gap: 10px;
            margin-bottom: 30px;
        }
        .workspace-tab {
            padding: 12px 30px;
            border: none;
            border-radius: 25px;
            cursor: pointer;
            font-size: 1em;
            font-weight: 600;
            transition: all 0.3s;
        }
        .workspace-tab.dev {
            background: #3498db;
            color: white;
        }
        .workspace-tab.staging {
            background: #f39c12;
            color: white;
        }
        .workspace-tab.prod {
            background: #e74c3c;
            color: white;
        }
        .workspace-tab:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 20px rgba(0,0,0,0.3);
        }
        .workspace-tab.active {
            transform: scale(1.1);
            box-shadow: 0 5px 25px rgba(0,0,0,0.4);
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
        }
        .card {
            background: rgba(255,255,255,0.05);
            border-radius: 15px;
            padding: 20px;
            border: 1px solid rgba(255,255,255,0.1);
            transition: all 0.3s;
        }
        .card:hover {
            transform: translateY(-5px);
            border-color: rgba(0,217,255,0.3);
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        }
        .card-header {
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 15px;
            padding-bottom: 15px;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        .card-icon {
            font-size: 2em;
        }
        .card-title {
            font-size: 1.3em;
            font-weight: 600;
        }
        .card-count {
            margin-left: auto;
            background: rgba(0,217,255,0.2);
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.9em;
        }
        .resource-list {
            list-style: none;
        }
        .resource-item {
            padding: 12px;
            margin: 8px 0;
            background: rgba(0,0,0,0.2);
            border-radius: 8px;
            display: flex;
            flex-direction: column;
            gap: 5px;
        }
        .resource-name {
            font-weight: 600;
            color: #00d9ff;
        }
        .resource-detail {
            font-size: 0.85em;
            color: #aaa;
        }
        .env-badge {
            display: inline-block;
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 0.75em;
            font-weight: 600;
        }
        .env-badge.dev { background: #3498db; }
        .env-badge.staging { background: #f39c12; }
        .env-badge.prod { background: #e74c3c; }
        .status-running {
            color: #00ff88;
        }
        .status-stopped {
            color: #ff6b6b;
        }
        .empty-state {
            text-align: center;
            padding: 30px;
            color: #666;
        }
        .comparison-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
        }
        .comparison-table th,
        .comparison-table td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        .comparison-table th {
            color: #888;
            font-weight: 500;
        }
        .refresh-btn {
            position: fixed;
            bottom: 30px;
            right: 30px;
            padding: 15px 25px;
            background: linear-gradient(90deg, #00d9ff, #00ff88);
            border: none;
            border-radius: 30px;
            color: #000;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
        }
        .refresh-btn:hover {
            transform: scale(1.05);
            box-shadow: 0 5px 20px rgba(0,217,255,0.4);
        }
        .info-box {
            background: rgba(0,217,255,0.1);
            border: 1px solid rgba(0,217,255,0.3);
            border-radius: 10px;
            padding: 15px;
            margin-bottom: 20px;
        }
        .info-box h3 {
            color: #00d9ff;
            margin-bottom: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🏗️ Terraform Workspaces</h1>
        <p class="subtitle">Multi-Environment Infrastructure Dashboard</p>

        <div class="workspace-tabs">
            <button class="workspace-tab dev active" onclick="showWorkspace('dev')">🔧 Development</button>
            <button class="workspace-tab staging" onclick="showWorkspace('staging')">🧪 Staging</button>
            <button class="workspace-tab prod" onclick="showWorkspace('prod')">🚀 Production</button>
        </div>

        <div class="info-box">
            <h3>📊 Environment Comparison</h3>
            <table class="comparison-table">
                <thead>
                    <tr>
                        <th>Setting</th>
                        <th>Development</th>
                        <th>Staging</th>
                        <th>Production</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Instance Type</td>
                        <td>t2.micro</td>
                        <td>t2.small</td>
                        <td>t2.large</td>
                    </tr>
                    <tr>
                        <td>Instance Count</td>
                        <td>1</td>
                        <td>2</td>
                        <td>3</td>
                    </tr>
                    <tr>
                        <td>Monitoring</td>
                        <td>❌ Disabled</td>
                        <td>✅ Enabled</td>
                        <td>✅ Enabled</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <div class="grid">
            <div class="card">
                <div class="card-header">
                    <span class="card-icon">💻</span>
                    <span class="card-title">EC2 Instances</span>
                    <span class="card-count" id="instance-count">0</span>
                </div>
                <ul class="resource-list" id="instance-list">
                    <li class="empty-state">Loading instances...</li>
                </ul>
            </div>

            <div class="card">
                <div class="card-header">
                    <span class="card-icon">🛡️</span>
                    <span class="card-title">Security Groups</span>
                    <span class="card-count" id="sg-count">0</span>
                </div>
                <ul class="resource-list" id="sg-list">
                    <li class="empty-state">Loading security groups...</li>
                </ul>
            </div>

            <div class="card">
                <div class="card-header">
                    <span class="card-icon">📁</span>
                    <span class="card-title">Terraform State</span>
                    <span class="card-count" id="state-count">-</span>
                </div>
                <ul class="resource-list" id="state-list">
                    <li class="empty-state">Loading state info...</li>
                </ul>
            </div>

            <div class="card">
                <div class="card-header">
                    <span class="card-icon">🔀</span>
                    <span class="card-title">Workspaces</span>
                    <span class="card-count" id="workspace-count">0</span>
                </div>
                <ul class="resource-list" id="workspace-list">
                    <li class="empty-state">Loading workspaces...</li>
                </ul>
            </div>
        </div>
    </div>

    <button class="refresh-btn" onclick="refreshData()">🔄 Refresh</button>

    <script>
        let currentWorkspace = 'dev';

        function showWorkspace(env) {
            currentWorkspace = env;
            document.querySelectorAll('.workspace-tab').forEach(tab => {
                tab.classList.remove('active');
            });
            document.querySelector(`.workspace-tab.${env}`).classList.add('active');
            refreshData();
        }

        async function refreshData() {
            try {
                const response = await fetch(`/api/data?workspace=${currentWorkspace}`);
                const data = await response.json();
                updateUI(data);
            } catch (error) {
                console.error('Error fetching data:', error);
            }
        }

        function updateUI(data) {
            // Update instances
            const instanceList = document.getElementById('instance-list');
            const instances = data.instances || [];
            document.getElementById('instance-count').textContent = instances.length;

            if (instances.length === 0) {
                instanceList.innerHTML = '<li class="empty-state">No instances found. Run terraform apply!</li>';
            } else {
                instanceList.innerHTML = instances.map(i => `
                    <li class="resource-item">
                        <span class="resource-name">${i.name || i.id}</span>
                        <span class="resource-detail">ID: ${i.id}</span>
                        <span class="resource-detail">Type: ${i.type || 'N/A'}</span>
                        <span class="resource-detail">State: <span class="${i.state === 'running' ? 'status-running' : 'status-stopped'}">${i.state || 'N/A'}</span></span>
                        <span class="resource-detail">Private IP: ${i.private_ip || 'N/A'}</span>
                    </li>
                `).join('');
            }

            // Update security groups
            const sgList = document.getElementById('sg-list');
            const sgs = data.security_groups || [];
            document.getElementById('sg-count').textContent = sgs.length;

            if (sgs.length === 0) {
                sgList.innerHTML = '<li class="empty-state">No security groups found.</li>';
            } else {
                sgList.innerHTML = sgs.map(sg => `
                    <li class="resource-item">
                        <span class="resource-name">${sg.name || sg.id}</span>
                        <span class="resource-detail">ID: ${sg.id}</span>
                        <span class="resource-detail">Rules: ${sg.rules || 'N/A'}</span>
                    </li>
                `).join('');
            }

            // Update workspaces
            const workspaceList = document.getElementById('workspace-list');
            const workspaces = data.workspaces || [];
            document.getElementById('workspace-count').textContent = workspaces.length;

            if (workspaces.length === 0) {
                workspaceList.innerHTML = '<li class="empty-state">No workspaces found.</li>';
            } else {
                workspaceList.innerHTML = workspaces.map(ws => `
                    <li class="resource-item">
                        <span class="resource-name">${ws.name}${ws.current ? ' (current)' : ''}</span>
                        <span class="resource-detail">State: ${ws.has_state ? '✅ Has resources' : '⚪ Empty'}</span>
                    </li>
                `).join('');
            }

            // Update state info
            const stateList = document.getElementById('state-list');
            const stateInfo = data.state_info || {};
            document.getElementById('state-count').textContent = stateInfo.resource_count || 0;

            stateList.innerHTML = `
                <li class="resource-item">
                    <span class="resource-name">Current Workspace</span>
                    <span class="resource-detail">${stateInfo.workspace || 'N/A'}</span>
                </li>
                <li class="resource-item">
                    <span class="resource-name">Resources Managed</span>
                    <span class="resource-detail">${stateInfo.resource_count || 0} resources</span>
                </li>
                <li class="resource-item">
                    <span class="resource-name">State Location</span>
                    <span class="resource-detail">${stateInfo.location || 'Local'}</span>
                </li>
            `;
        }

        // Initial load
        refreshData();
        // Auto-refresh every 10 seconds
        setInterval(refreshData, 10000);
    </script>
</body>
</html>
"""

class DashboardHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, use_aws=False, **kwargs):
        self.use_aws = use_aws
        super().__init__(*args, **kwargs)

    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode())
        elif self.path.startswith('/api/data'):
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            data = self.get_resource_data()
            self.wfile.write(json.dumps(data).encode())
        else:
            super().do_GET()

    def get_resource_data(self):
        """Get resource data from AWS/LocalStack and Terraform."""
        data = {
            'instances': [],
            'security_groups': [],
            'workspaces': [],
            'state_info': {}
        }

        # Set AWS endpoint for LocalStack
        env = os.environ.copy()
        if not self.use_aws:
            env['AWS_ENDPOINT_URL'] = 'http://localhost:4566'
            env['AWS_ACCESS_KEY_ID'] = 'test'
            env['AWS_SECRET_ACCESS_KEY'] = 'test'
            env['AWS_DEFAULT_REGION'] = 'us-east-1'

        # Get EC2 instances
        try:
            cmd = ['aws', 'ec2', 'describe-instances', '--output', 'json']
            if not self.use_aws:
                cmd.extend(['--endpoint-url', 'http://localhost:4566'])
            result = subprocess.run(cmd, capture_output=True, text=True, env=env)
            if result.returncode == 0:
                ec2_data = json.loads(result.stdout)
                for reservation in ec2_data.get('Reservations', []):
                    for instance in reservation.get('Instances', []):
                        name = ''
                        for tag in instance.get('Tags', []):
                            if tag['Key'] == 'Name':
                                name = tag['Value']
                        data['instances'].append({
                            'id': instance.get('InstanceId', 'N/A'),
                            'name': name,
                            'type': instance.get('InstanceType', 'N/A'),
                            'state': instance.get('State', {}).get('Name', 'N/A'),
                            'private_ip': instance.get('PrivateIpAddress', 'N/A'),
                            'public_ip': instance.get('PublicIpAddress', 'N/A')
                        })
        except Exception as e:
            print(f"Error getting instances: {e}")

        # Get Security Groups
        try:
            cmd = ['aws', 'ec2', 'describe-security-groups', '--output', 'json']
            if not self.use_aws:
                cmd.extend(['--endpoint-url', 'http://localhost:4566'])
            result = subprocess.run(cmd, capture_output=True, text=True, env=env)
            if result.returncode == 0:
                sg_data = json.loads(result.stdout)
                for sg in sg_data.get('SecurityGroups', []):
                    rules = len(sg.get('IpPermissions', [])) + len(sg.get('IpPermissionsEgress', []))
                    data['security_groups'].append({
                        'id': sg.get('GroupId', 'N/A'),
                        'name': sg.get('GroupName', 'N/A'),
                        'rules': f"{rules} rules"
                    })
        except Exception as e:
            print(f"Error getting security groups: {e}")

        # Get Terraform workspaces
        try:
            result = subprocess.run(
                ['terraform', 'workspace', 'list'],
                capture_output=True, text=True, cwd='.'
            )
            if result.returncode == 0:
                for line in result.stdout.strip().split('\n'):
                    line = line.strip()
                    if line:
                        current = line.startswith('*')
                        name = line.replace('*', '').strip()
                        data['workspaces'].append({
                            'name': name,
                            'current': current,
                            'has_state': os.path.exists(f'terraform.tfstate.d/{name}/terraform.tfstate')
                        })
        except Exception as e:
            print(f"Error getting workspaces: {e}")

        # Get current workspace info
        try:
            result = subprocess.run(
                ['terraform', 'workspace', 'show'],
                capture_output=True, text=True, cwd='.'
            )
            if result.returncode == 0:
                data['state_info']['workspace'] = result.stdout.strip()
        except Exception:
            data['state_info']['workspace'] = 'N/A'

        # Count resources in state
        try:
            result = subprocess.run(
                ['terraform', 'state', 'list'],
                capture_output=True, text=True, cwd='.'
            )
            if result.returncode == 0:
                resources = [r for r in result.stdout.strip().split('\n') if r]
                data['state_info']['resource_count'] = len(resources)
            else:
                data['state_info']['resource_count'] = 0
        except Exception:
            data['state_info']['resource_count'] = 0

        data['state_info']['location'] = 'terraform.tfstate.d/<workspace>/'

        return data

    def log_message(self, format, *args):
        """Suppress logging."""
        pass


def run_server(use_aws=False):
    """Run the dashboard server."""
    handler = lambda *args, **kwargs: DashboardHandler(*args, use_aws=use_aws, **kwargs)

    with socketserver.TCPServer(("", PORT), handler) as httpd:
        mode = "Real AWS" if use_aws else "LocalStack"
        print(f"\n🏗️  Terraform Workspaces Dashboard")
        print(f"{'=' * 50}")
        print(f"Mode: {mode}")
        print(f"Dashboard: http://localhost:{PORT}")
        print(f"\nPress Ctrl+C to stop\n")

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\nShutting down dashboard...")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Terraform Workspaces Dashboard')
    parser.add_argument('--aws', action='store_true', help='Use real AWS instead of LocalStack')
    args = parser.parse_args()

    run_server(use_aws=args.aws)
