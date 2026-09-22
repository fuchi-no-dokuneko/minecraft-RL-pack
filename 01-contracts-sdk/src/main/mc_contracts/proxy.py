import subprocess
import yaml


def launch(app, cert, key, mcp=False):
    root, data = app.parent, app / "data"
    port = yaml.safe_load((app / "config/port-config.yaml").read_text())["ports"][0]
    host = "127.0.0.1" if port["policy"] == "local" else "0.0.0.0"
    if port["policy"] == "standard" or port["enable_whitelist"]:
        raise ValueError("network policy adapter not yet implemented; no fallback to public")
    backend = "mcp.sock" if mcp else "http.sock"
    routes = f"location / {{ proxy_pass http://unix:{data / backend}:; proxy_buffering off; }}"
    if mcp and (root/'08-jev-adapter').is_dir():
        routes+=f"\nlocation /jev/ {{ proxy_pass http://unix:{root / '08-jev-adapter/data/jev.sock'}:; proxy_buffering off; }}"
    if not mcp:
        routes = f"""
location /mcwire.WorldLink/ {{ client_max_body_size 0; grpc_pass grpc://unix:{data / 'grpc.sock'}; grpc_read_timeout 1d; }}
location /api/ {{ proxy_pass http://unix:{data / backend}:; proxy_buffering off; }}
location / {{ root {root / '07-webui/dist'}; try_files $uri /index.html; }}
"""
    config = f"""
daemon off;
pid {data / 'nginx.pid'};
error_log {data / 'nginx-error.log'};
events {{ worker_connections 1024; }}
http {{
 access_log {data / 'nginx-access.log'};
 client_body_temp_path {data / 'client-body'};
 proxy_temp_path {data / 'proxy-temp'};
 fastcgi_temp_path {data / 'fastcgi-temp'};
 uwsgi_temp_path {data / 'uwsgi-temp'};
 scgi_temp_path {data / 'scgi-temp'};
 types {{ text/html html; text/css css; application/javascript js; image/png png; }}
 server {{
  listen {host}:{port['port']} ssl http2;
  ssl_certificate {cert};
  ssl_certificate_key {key};
  ssl_protocols TLSv1.2 TLSv1.3;
  client_max_body_size 16m;
  {routes}
 }}
}}
"""
    target = data / "nginx.conf"
    target.write_text(config)
    binary = root / ".local-tool/nginx/usr/sbin/nginx"
    command = [str(binary), "-p", str(data), "-c", str(target)]
    subprocess.run(command + ["-t"], check=True, capture_output=True)
    return subprocess.Popen(command)
